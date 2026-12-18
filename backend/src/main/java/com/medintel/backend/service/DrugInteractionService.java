package com.medintel.backend.service;

import java.util.List;
import java.util.Map;
import java.util.HashMap;
import java.util.ArrayList;
import java.util.Optional;
import java.util.Locale;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import com.medintel.backend.dto.InteractionAIRequest;
import com.medintel.backend.dto.InteractionCheckResultDTO;
import com.medintel.backend.entity.Drug;
import com.medintel.backend.entity.DrugInteraction;
import com.medintel.backend.exception.ResourceNotFoundException;
import com.medintel.backend.repository.DrugInteractionRepository;
import com.medintel.backend.repository.DrugRepository;

@Service
public class DrugInteractionService {

    private static final Logger logger = LoggerFactory.getLogger(DrugInteractionService.class);

    @Autowired
    private DrugInteractionRepository repository;

    @Autowired
    private DrugRepository drugRepository;

    @Autowired
    private AIService aiService;

    // Add Interaction
    public DrugInteraction addInteraction(DrugInteraction interaction) {
        logger.info("Adding interaction between {} and {}", interaction.getDrug1(), interaction.getDrug2());
        DrugInteraction savedInteraction = repository.save(interaction);
        logger.info("Interaction saved successfully. ID: {}", savedInteraction.getId());
        return savedInteraction;
    }

    // Get All Interactions
    public List<DrugInteraction> getAllInteractions() {
        logger.info("Fetching all drug interactions");
        return repository.findAll();
    }

    // Get Interaction By ID
    public DrugInteraction getInteractionById(Long id) {
        logger.info("Fetching interaction with ID: {}", id);
        return repository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Interaction not found with ID: " + id));
    }

    /**
     * Core Stereochemistry-Aware & Internet-Grounded Interaction Checker Pipeline
     */
    @SuppressWarnings("unchecked")
    public InteractionCheckResultDTO evaluateInteraction(String drug1, String drug2) {
        logger.info("Evaluating interaction check between '{}' and '{}'", drug1, drug2);

        InteractionCheckResultDTO result = new InteractionCheckResultDTO();
        result.setDrug1(drug1);
        result.setDrug2(drug2);

        // 1. Perform database lookup & comparison
        Optional<Drug> optA = drugRepository.findFirstByDrugNameIgnoreCaseOrNormalizedNameIgnoreCase(drug1, drug1.toLowerCase(Locale.ROOT));
        Optional<Drug> optB = drugRepository.findFirstByDrugNameIgnoreCaseOrNormalizedNameIgnoreCase(drug2, drug2.toLowerCase(Locale.ROOT));

        boolean existsA = optA.isPresent();
        boolean existsB = optB.isPresent();

        List<DrugInteraction> interactions = repository.findInteractionBidirectional(drug1, drug2);
        boolean dbInterFound = interactions != null && !interactions.isEmpty();
        DrugInteraction dbInter = dbInterFound ? interactions.get(0) : null;

        boolean isStereoMatch = false;
        String parentName = null;
        if (existsA && existsB) {
            Drug drugEntityA = optA.get();
            Drug drugEntityB = optB.get();
            isStereoMatch = isStereochemicalPair(drugEntityA, drugEntityB);
            if (isStereoMatch) {
                parentName = drugEntityA.getParentDrugName() != null ? drugEntityA.getParentDrugName() : drugEntityA.getDrugName();
            }
        }

        // Attach internal dataset comparison metadata
        Map<String, Object> internalComp = new HashMap<>();
        internalComp.put("provenance", "MedIntel Historical PostgreSQL Dataset (Verified Baseline)");
        internalComp.put("drug1RecognizedInDb", existsA);
        internalComp.put("drug2RecognizedInDb", existsB);
        internalComp.put("dbInteractionFound", dbInterFound);
        if (dbInterFound) {
            internalComp.put("dbSeverity", dbInter.getSeverity());
            internalComp.put("dbInteractionText", dbInter.getInteraction());
            internalComp.put("dbMechanism", dbInter.getMechanism());
            internalComp.put("dbRecommendation", dbInter.getRecommendation());
            internalComp.put("dbSource", dbInter.getSource());
        }
        if (isStereoMatch) {
            internalComp.put("dbStereochemicalRelationship", true);
            internalComp.put("dbParentDrugName", parentName);
        }
        result.setInternalDatasetComparison(internalComp);
        if (dbInter != null) {
            result.setInteraction(dbInter);
        }

        // 2. Fetch live online authoritative evidence (openFDA / DailyMed / MedlinePlus)
        Map<String, Object> onlineBundle = aiService.fetchOnlineInteractionEvidence(drug1, drug2);

        if (onlineBundle != null) {
            String onlineStatus = (String) onlineBundle.get("status_state");
            String onlineSeverity = (String) onlineBundle.get("source_supported_severity");
            String limitations = (String) onlineBundle.get("limitations");
            String retrievedAt = (String) onlineBundle.get("retrieved_at");
            List<Map<String, Object>> evidenceItems = (List<Map<String, Object>>) onlineBundle.get("evidence_items");
            List<Map<String, Object>> consulted = (List<Map<String, Object>>) onlineBundle.get("sources_consulted");

            result.setLimitations(limitations);
            result.setRetrievedAt(retrievedAt);
            result.setSourcesConsulted(consulted);

            List<Map<String, Object>> onlineSources = new ArrayList<>();
            List<String> findings = new ArrayList<>();
            List<String> warnings = new ArrayList<>();

            if (evidenceItems != null) {
                for (Map<String, Object> item : evidenceItems) {
                    Map<String, Object> src = new HashMap<>();
                    src.put("source", item.get("source_name"));
                    src.put("source_type", item.get("source_type"));
                    src.put("url", item.get("source_url"));
                    src.put("section", item.get("section"));
                    src.put("update_date", item.get("update_date"));
                    String content = (String) item.get("content");
                    src.put("snippet", content != null && content.length() > 300 ? content.substring(0, 300) + "..." : content);
                    onlineSources.add(src);

                    String sec = item.get("section") != null ? ((String) item.get("section")).toLowerCase(Locale.ROOT) : "";
                    if (sec.contains("boxed warning")) {
                        warnings.add("FDA Boxed Warning: " + (content != null && content.length() > 250 ? content.substring(0, 250) + "..." : content));
                    } else if (sec.contains("contraindication")) {
                        warnings.add("Contraindication: " + (content != null && content.length() > 250 ? content.substring(0, 250) + "..." : content));
                    } else if (sec.contains("interaction")) {
                        findings.add("Interaction finding: " + (content != null && content.length() > 250 ? content.substring(0, 250) + "..." : content));
                    }
                }
            }
            result.setOnlineSources(onlineSources);
            result.setFindings(findings);
            result.setWarnings(warnings);

            // Enforce Stereochemical Relationship detection
            if (isStereoMatch) {
                result.setStatusState("STEREOCHEMICAL_RELATIONSHIP");
                result.setInteractionFound(false);
                result.setMessage("Stereochemical Relationship Detected");
                result.setWarningNote("These medications represent different stereoisomeric forms (R/S enantiomers) of the same parent drug (" + parentName + "). The current MedIntel dataset does not contain a specific interaction record for this pair.");
                return result;
            }

            // Confirm medication identities
            if (!existsA || !existsB) {
                boolean verifiedOnlineA = existsA || (onlineSources != null && onlineSources.stream().anyMatch(s -> {
                    String sec = (String) s.get("section");
                    String snip = (String) s.get("snippet");
                    return (sec != null && sec.toLowerCase().contains(drug1.toLowerCase())) ||
                           (snip != null && snip.toLowerCase().contains(drug1.toLowerCase()));
                }));
                boolean verifiedOnlineB = existsB || (onlineSources != null && onlineSources.stream().anyMatch(s -> {
                    String sec = (String) s.get("section");
                    String snip = (String) s.get("snippet");
                    return (sec != null && sec.toLowerCase().contains(drug2.toLowerCase())) ||
                           (snip != null && snip.toLowerCase().contains(drug2.toLowerCase()));
                }));

                if (!verifiedOnlineA || !verifiedOnlineB) {
                    result.setStatusState("DRUG_NOT_FOUND");
                    result.setInteractionFound(false);
                    result.setMessage("Medication Not Recognized");
                    if (!verifiedOnlineA && !verifiedOnlineB) {
                        result.setMissingDrugName(drug1 + " & " + drug2);
                        result.setWarningNote("Neither '" + drug1 + "' nor '" + drug2 + "' could be identified in official online registries (RxNav/openFDA) or the MedIntel catalog.");
                    } else if (!verifiedOnlineA) {
                        result.setMissingDrugName(drug1);
                        result.setWarningNote("Medication '" + drug1 + "' could not be validated in official registries.");
                    } else {
                        result.setMissingDrugName(drug2);
                        result.setWarningNote("Medication '" + drug2 + "' could not be validated in official registries.");
                    }
                    return result;
                }
            }

            if ("EVIDENCE_FOUND".equals(onlineStatus) || dbInterFound) {
                result.setStatusState("INTERACTION_VERIFIED");
                result.setInteractionFound(true);
                if (dbInterFound && "EVIDENCE_FOUND".equals(onlineStatus)) {
                    result.setMessage("Verified interaction found in MedIntel database and confirmed in official FDA & NLM sources for " + drug1 + " and " + drug2 + ".");
                } else if (dbInterFound) {
                    result.setMessage("Verified interaction found in MedIntel database between " + dbInter.getDrug1() + " and " + dbInter.getDrug2() + ".");
                } else {
                    result.setMessage("Verified medical evidence retrieved from U.S. FDA & NLM sources for " + drug1 + " and " + drug2 + ".");
                }
                result.setSourceSupportedSeverity(onlineSeverity != null ? onlineSeverity : (dbInter != null ? dbInter.getSeverity() : "Unspecified / Clinical Monitoring Advised"));
                return result;
            } else if ("DRUG_IDENTITY_AMBIGUOUS".equals(onlineStatus)) {
                result.setStatusState("DRUG_IDENTITY_AMBIGUOUS");
                result.setInteractionFound(false);
                result.setMessage("Medication Name Ambiguous");
                result.setWarningNote(limitations);
                return result;
            } else if ("DRUG_NOT_RECOGNIZED".equals(onlineStatus) && !existsA && !existsB) {
                result.setStatusState("DRUG_NOT_FOUND");
                result.setInteractionFound(false);
                result.setMessage("Medication Not Recognized");
                result.setMissingDrugName(drug1 + " & " + drug2);
                result.setWarningNote("Neither '" + drug1 + "' nor '" + drug2 + "' could be identified in official online registries (RxNav/openFDA) or the MedIntel catalog.");
                return result;
            } else if ("NO_RELEVANT_EVIDENCE_FOUND".equals(onlineStatus)) {
                result.setStatusState("NO_VERIFIED_INTERACTION");
                result.setInteractionFound(false);
                result.setMessage("No Verified Interaction Record in Official Labeling or MedIntel Dataset");
                result.setWarningNote(limitations);
                return result;
            }
        }

        // 3. Fallback when online retrieval service is unreachable:
        // Use PostgreSQL verified baseline with clear offline caveat
        if (isStereoMatch) {
            result.setStatusState("STEREOCHEMICAL_RELATIONSHIP");
            result.setInteractionFound(false);
            result.setMessage("Stereochemical Relationship Detected");
            result.setWarningNote("These medications represent different stereoisomeric forms (R/S enantiomers) of the same parent drug (" + parentName + "). The current dataset does not contain a specific interaction record for this pair.");
            return result;
        }

        if (dbInterFound) {
            result.setStatusState("INTERACTION_VERIFIED");
            result.setInteractionFound(true);
            result.setMessage("Verified interaction found in MedIntel historical database between " + dbInter.getDrug1() + " and " + dbInter.getDrug2() + ".");
            result.setSourceSupportedSeverity(dbInter.getSeverity());
            result.setWarningNote("Online labeling service was unreachable; displaying verified internal database record.");
            return result;
        }

        if (!existsA || !existsB) {
            result.setStatusState("DRUG_NOT_FOUND");
            result.setInteractionFound(false);
            result.setMessage("Medication Not Found");
            if (!existsA && !existsB) {
                result.setMissingDrugName(drug1 + " & " + drug2);
                result.setWarningNote("Neither '" + drug1 + "' nor '" + drug2 + "' was found in the MedIntel database catalog.");
            } else if (!existsA) {
                result.setMissingDrugName(drug1);
                result.setWarningNote("Medication '" + drug1 + "' was not found in the MedIntel database catalog.");
            } else {
                result.setMissingDrugName(drug2);
                result.setWarningNote("Medication '" + drug2 + "' was not found in the MedIntel database catalog.");
            }
            return result;
        }

        result.setStatusState("NO_VERIFIED_INTERACTION");
        result.setInteractionFound(false);
        result.setMessage("No Verified Interaction Record");
        result.setWarningNote("No verified interaction record was found for this pair in the current MedIntel dataset.");
        return result;
    }

    private boolean isStereochemicalPair(Drug a, Drug b) {
        // Match parent drug name if populated
        if (a.getParentDrugName() != null && b.getParentDrugName() != null) {
            if (a.getParentDrugName().equalsIgnoreCase(b.getParentDrugName())) {
                if (a.getStereochemistry() != null && b.getStereochemistry() != null) {
                    if (!a.getStereochemistry().equalsIgnoreCase(b.getStereochemistry())) {
                        return true;
                    }
                }
            }
        }

        // Match canonical ATC code if both exist and names indicate enantiomer prefixes
        if (a.getCanonicalAtc() != null && b.getCanonicalAtc() != null && a.getCanonicalAtc().equalsIgnoreCase(b.getCanonicalAtc())) {
            String normA = a.getNormalizedName() != null ? a.getNormalizedName() : a.getDrugName().toLowerCase(Locale.ROOT);
            String normB = b.getNormalizedName() != null ? b.getNormalizedName() : b.getDrugName().toLowerCase(Locale.ROOT);
            if ((normA.startsWith("(r)-") && normB.startsWith("(s)-")) || (normA.startsWith("(s)-") && normB.startsWith("(r)-"))) {
                return true;
            }
        }

        return false;
    }

    // Deprecated legacy method for backwards compatibility
    public DrugInteraction checkInteraction(String drug1, String drug2) {
        InteractionCheckResultDTO res = evaluateInteraction(drug1, drug2);
        if (res.isInteractionFound() && res.getInteraction() != null) {
            return res.getInteraction();
        }
        throw new ResourceNotFoundException(res.getWarningNote() != null ? res.getWarningNote() : "No verified interaction record was found for this pair in the current MedIntel dataset.");
    }

    // Explain Interaction using AI
    public String getInteractionExplanation(String drug1, String drug2) {
        logger.info("Generating AI explanation for {} and {}", drug1, drug2);

        InteractionCheckResultDTO checkResult = evaluateInteraction(drug1, drug2);

        if ("STEREOCHEMICAL_RELATIONSHIP".equals(checkResult.getStatusState())) {
            return "STEREOCHEMICAL NOTICE: " + checkResult.getWarningNote();
        }

        if (!checkResult.isInteractionFound() || checkResult.getInteraction() == null) {
            return "No verified interaction record was found in the current MedIntel database for " + drug1 + " and " + drug2 + ".";
        }

        DrugInteraction interaction = checkResult.getInteraction();

        InteractionAIRequest request = new InteractionAIRequest();
        request.setDrug1(interaction.getDrug1());
        request.setDrug2(interaction.getDrug2());
        request.setSeverity(interaction.getSeverity());
        request.setInteraction(interaction.getInteraction());
        request.setRecommendation(interaction.getRecommendation());

        String explanation = aiService.explainInteraction(request);
        logger.info("AI explanation generated successfully");
        return explanation;
    }

    // Update Interaction
    public DrugInteraction updateInteraction(Long id, DrugInteraction updatedInteraction) {
        logger.info("Updating interaction with ID: {}", id);
        DrugInteraction interaction = repository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Interaction not found with ID: " + id));

        interaction.setDrug1(updatedInteraction.getDrug1());
        interaction.setDrug2(updatedInteraction.getDrug2());
        interaction.setSeverity(updatedInteraction.getSeverity());
        interaction.setInteraction(updatedInteraction.getInteraction());
        interaction.setRecommendation(updatedInteraction.getRecommendation());
        interaction.setSource(updatedInteraction.getSource());

        return repository.save(interaction);
    }

    // Delete Interaction
    public void deleteInteraction(Long id) {
        logger.info("Deleting interaction with ID: {}", id);
        if (!repository.existsById(id)) {
            throw new ResourceNotFoundException("Interaction not found with ID: " + id);
        }
        repository.deleteById(id);
    }
}