package org.lektpdf.research;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.verapdf.gf.foundry.VeraGreenfieldFoundryProvider;
import org.verapdf.pdfa.Foundries;
import org.verapdf.pdfa.PDFAParser;
import org.verapdf.pdfa.PDFAValidator;
import org.verapdf.pdfa.flavours.PDFAFlavour;
import org.verapdf.pdfa.results.TestAssertion;
import org.verapdf.pdfa.results.ValidationResult;
import org.verapdf.pdfa.validation.profiles.Rule;
import org.verapdf.pdfa.validation.profiles.RuleId;
import org.verapdf.pdfa.validation.profiles.ValidationProfile;

import java.io.BufferedReader;
import java.io.File;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.*;

/**
 * 100% open-source persistent JSON-lines benchmark daemon wrapping official
 * veraPDF 1.30.4 Greenfield + wcag-validation (MPLv2+).
 *
 * Reads one JSON request per line on stdin:
 *   {"pdf": "/path/to/file.pdf", "flavours": ["ua1", "ua2", "wcag22"]}
 * Writes one JSON response per line on stdout.
 */
public final class OpenVeraPdfWcagDaemon {

    private static final ObjectMapper MAPPER = new ObjectMapper();
    private static final int MAX_FAILURES_PER_RULE = 2500;

    private static PDFAFlavour parseFlavour(String key) {
        if (key == null) return PDFAFlavour.PDFUA_1;
        switch (key.trim().toLowerCase(Locale.ROOT)) {
            case "ua2":
            case "pdfua2":
                return PDFAFlavour.PDFUA_2;
            case "wcag22":
            case "wcag":
                return PDFAFlavour.WCAG_2_2_MACHINE;
            case "ua1":
            case "pdfua1":
            default:
                return PDFAFlavour.PDFUA_1;
        }
    }

    private static Map<String, Object> runOneFlavour(File pdfFile, String flavourKey) {
        Map<String, Object> out = new LinkedHashMap<>();
        long t0 = System.currentTimeMillis();
        PDFAFlavour flavour = parseFlavour(flavourKey);
        try (PDFAParser parser = Foundries.defaultInstance().createParser(pdfFile, flavour);
             PDFAValidator validator = Foundries.defaultInstance().createValidator(
                 flavour, MAX_FAILURES_PER_RULE, false, false, false)) {

            ValidationResult result = validator.validate(parser);
            ValidationProfile profile = result.getValidationProfile();
            Map<RuleId, Integer> failedChecksMap = result.getFailedChecks();

            Map<RuleId, Integer> assertionCounts = new LinkedHashMap<>();
            Map<RuleId, String> sampleError = new LinkedHashMap<>();
            if (result.getTestAssertions() != null) {
                for (TestAssertion ta : result.getTestAssertions()) {
                    if (ta.getStatus() == TestAssertion.Status.FAILED) {
                        assertionCounts.merge(ta.getRuleId(), 1, Integer::sum);
                        if (!sampleError.containsKey(ta.getRuleId()) && ta.getErrorMessage() != null) {
                            sampleError.put(ta.getRuleId(), ta.getErrorMessage());
                        }
                    }
                }
            }

            Set<RuleId> allFailed = new LinkedHashSet<>();
            if (failedChecksMap != null) allFailed.addAll(failedChecksMap.keySet());
            allFailed.addAll(assertionCounts.keySet());

            List<Map<String, Object>> failedRules = new ArrayList<>();
            int totalFailedChecks = 0;
            for (RuleId rid : allFailed) {
                int cnt = (failedChecksMap != null && failedChecksMap.containsKey(rid))
                    ? failedChecksMap.get(rid)
                    : assertionCounts.getOrDefault(rid, 0);
                totalFailedChecks += cnt;
                Rule rule = profile != null ? profile.getRuleByRuleId(rid) : null;
                Map<String, Object> row = new LinkedHashMap<>();
                String specEnum = rid.getSpecification().name();
                row.put("rule_id", specEnum + ":" + rid.getClause() + "-" + rid.getTestNumber());
                row.put("spec", specEnum);
                row.put("spec_label", rid.getSpecification().getId());
                row.put("clause", rid.getClause());
                row.put("test_number", rid.getTestNumber());
                row.put("object", rule != null && rule.getObject() != null ? rule.getObject() : "");
                row.put("failed_checks", cnt);
                if (sampleError.containsKey(rid)) {
                    String msg = sampleError.get(rid);
                    row.put("sample_message", msg.length() > 160 ? msg.substring(0, 160) : msg);
                }
                failedRules.add(row);
            }
            failedRules.sort((a, b) -> Integer.compare(
                ((Number) b.get("failed_checks")).intValue(),
                ((Number) a.get("failed_checks")).intValue()
            ));

            out.put("status", "ok");
            out.put("flavour", flavourKey);
            out.put("profile_name", result.getProfileDetails() != null ? result.getProfileDetails().getName() : flavour.toString());
            out.put("compliant", result.isCompliant());
            out.put("total_rules_checked", profile != null && profile.getRules() != null ? profile.getRules().size() : 0);
            out.put("total_assertions", result.getTotalAssertions());
            out.put("failed_rules_count", failedRules.size());
            out.put("failed_checks", totalFailedChecks);
            out.put("failed_rules", failedRules);
            out.put("duration_ms", System.currentTimeMillis() - t0);
        } catch (Throwable t) {
            out.put("status", "error");
            out.put("flavour", flavourKey);
            out.put("error", t.getClass().getSimpleName() + ": " + String.valueOf(t.getMessage()));
            out.put("duration_ms", System.currentTimeMillis() - t0);
        }
        return out;
    }

    public static void main(String[] args) throws Exception {
        System.setProperty("org.slf4j.simpleLogger.defaultLogLevel", "error");
        VeraGreenfieldFoundryProvider.initialise();

        if (args.length >= 1 && "--single".equals(args[0]) && args.length >= 2) {
            File f = new File(args[1]);
            List<String> flavours = args.length >= 3
                ? Arrays.asList(args[2].split(","))
                : Arrays.asList("ua1", "ua2", "wcag22");
            Map<String, Object> resp = new LinkedHashMap<>();
            resp.put("pdf", f.getAbsolutePath());
            for (String fl : flavours) {
                resp.put(fl, runOneFlavour(f, fl));
            }
            System.out.println(MAPPER.writeValueAsString(resp));
            return;
        }

        // Persistent daemon mode: line-delimited JSON on stdin -> stdout
        try (BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8))) {
            String line;
            while ((line = br.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty()) continue;
                Map<String, Object> resp = new LinkedHashMap<>();
                try {
                    JsonNode req = MAPPER.readTree(line);
                    if (req.has("ping")) {
                        resp.put("pong", true);
                        resp.put("verapdf", "1.30.4");
                        System.out.println(MAPPER.writeValueAsString(resp));
                        System.out.flush();
                        continue;
                    }
                    String pdfPath = req.path("pdf").asText("");
                    File f = new File(pdfPath);
                    if (!f.isFile()) {
                        resp.put("status", "error");
                        resp.put("error", "File not found: " + pdfPath);
                        System.out.println(MAPPER.writeValueAsString(resp));
                        System.out.flush();
                        continue;
                    }
                    List<String> flavours = new ArrayList<>();
                    if (req.has("flavours") && req.get("flavours").isArray()) {
                        for (JsonNode n : req.get("flavours")) flavours.add(n.asText());
                    } else {
                        flavours.addAll(Arrays.asList("ua1", "ua2", "wcag22"));
                    }
                    resp.put("status", "ok");
                    resp.put("pdf", pdfPath);
                    for (String fl : flavours) {
                        resp.put(fl, runOneFlavour(f, fl));
                    }
                } catch (Throwable t) {
                    resp.put("status", "error");
                    resp.put("error", t.getClass().getSimpleName() + ": " + String.valueOf(t.getMessage()));
                }
                System.out.println(MAPPER.writeValueAsString(resp));
                System.out.flush();
            }
        }
    }
}
