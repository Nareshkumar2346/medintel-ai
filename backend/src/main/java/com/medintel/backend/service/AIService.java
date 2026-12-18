package com.medintel.backend.service;

import java.util.*;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.client.SimpleClientHttpRequestFactory;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

import com.medintel.backend.dto.*;
import com.medintel.backend.entity.Drug;
import com.medintel.backend.entity.DrugInteraction;
import com.medintel.backend.repository.DrugInteractionRepository;
import com.medintel.backend.repository.DrugRepository;

@Service
public class AIService {

    private static final Logger logger = LoggerFactory.getLogger(AIService.class);

    @Autowired
    private RestTemplate restTemplate;

    @Autowired
    private DrugRepository drugRepository;

    @Autowired
    private DrugInteractionRepository drugInteractionRepository;

    // FastAPI URLs
    private static final String AI_API_URL = "http://127.0.0.1:8000/predict";
    private static final String DRUG_EXPLAIN_URL = "http://127.0.0.1:8000/drug/explain";
    private static final String INTERACTION_AI_URL = "http://127.0.0.1:8000/interaction/";
    private static final String CHAT_AI_URL = "http://127.0.0.1:8000/api/ai/chat";
    private static final String STATUS_AI_URL = "http://127.0.0.1:8000/api/ai/status";
    private static final String INTERACTION_EVIDENCE_URL = "http://127.0.0.1:8000/api/ai/interaction/evidence";

    public String askAI(String question) {
        try {
            AIRequest request = new AIRequest(question);
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            HttpEntity<AIRequest> entity = new HttpEntity<>(request, headers);

            AIResponse response = restTemplate.postForObject(AI_API_URL, entity, AIResponse.class);

            if (response == null || response.getAnswer() == null) {
                return "No response received from MedIntel AI Service.";
            }

            return response.getAnswer();
        } catch (Exception e) {
            logger.error("Error communicating with AI FastAPI service: {}", e.getMessage());
            return "MedIntel AI Service is currently unavailable. Please verify FastAPI is running on port 8000.";
        }
    }

    public ChatDTOResponse chat(ChatDTORequest request) {
        try {
            String message = request.getMessage();

            // Perform PostgreSQL verification lookup if the message asks about drug interactions or drug facts
            String verifiedContext = lookupVerifiedContext(message);
            if (verifiedContext != null && !verifiedContext.isEmpty()) {
                request.setVerifiedContext(verifiedContext);
            }

            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            HttpEntity<ChatDTORequest> entity = new HttpEntity<>(request, headers);

            ChatDTOResponse response = restTemplate.postForObject(CHAT_AI_URL, entity, ChatDTOResponse.class);
            return response != null ? response : createErrorResponse("No response returned from MedIntel AI chatbot.");
        } catch (Exception e) {
            logger.error("Error in AI Chat service: {}", e.getMessage());
            return createErrorResponse("MedIntel AI Chat Service unavailable. Please check FastAPI backend (:8000).");
        }
    }

    private String lookupVerifiedContext(String message) {
        if (message == null || message.trim().isEmpty()) {
            return null;
        }

        String lower = message.toLowerCase(Locale.ROOT);

        // Fetch all drugs and extract distinct single drug names
        List<Drug> allDrugs = drugRepository.findAll();
        Set<String> matchedDrugSet = new LinkedHashSet<>();

        // Sort drugs by length descending so specific single drug names are matched cleanly
        allDrugs.sort((a, b) -> Integer.compare(b.getDrugName().length(), a.getDrugName().length()));

        for (Drug d : allDrugs) {
            String dName = d.getDrugName();
            if (dName == null || dName.trim().isEmpty()) continue;

            // Ignore long composite entries with ' and ', ', ', ' with ' for multi-pair matching
            String dNameLower = dName.toLowerCase(Locale.ROOT);
            if (dNameLower.contains(" and ") || dNameLower.contains(", ") || dNameLower.contains(" with ")) {
                continue;
            }

            if (lower.contains(dNameLower)) {
                matchedDrugSet.add(dName);
            }
        }

        List<String> matchedDrugs = new ArrayList<>(matchedDrugSet);

        // Evaluate ALL pairwise combinations if 2 or more drugs matched
        if (matchedDrugs.size() >= 2) {
            StringBuilder sb = new StringBuilder("VERIFIED MEDINTEL DATABASE LOOKUP:\n");
            boolean foundAnyInteraction = false;

            for (int i = 0; i < matchedDrugs.size(); i++) {
                for (int j = i + 1; j < matchedDrugs.size(); j++) {
                    String d1 = matchedDrugs.get(i);
                    String d2 = matchedDrugs.get(j);

                    List<DrugInteraction> interList = drugInteractionRepository.findInteractionBidirectional(d1, d2);
                    if (interList != null && !interList.isEmpty()) {
                        foundAnyInteraction = true;
                        DrugInteraction inter = interList.get(0);
                        sb.append(String.format(
                            "• VERIFIED INTERACTION FOUND (%s + %s): Details: %s | Severity: %s | Recommendation: %s\n",
                            inter.getDrug1(), inter.getDrug2(), inter.getInteraction(), inter.getSeverity(), inter.getRecommendation()
                        ));
                    } else {
                        sb.append(String.format(
                            "• NO VERIFIED INTERACTION FOUND IN MEDINTEL DATASET between '%s' and '%s'.\n", d1, d2
                        ));
                    }
                }
            }

            return sb.toString();
        } else if (matchedDrugs.size() == 1) {
            String dName = matchedDrugs.get(0);
            List<Drug> found = drugRepository.findByDrugNameContainingIgnoreCase(dName);
            if (!found.isEmpty()) {
                Drug d = found.get(0);
                return String.format(
                    "VERIFIED MEDINTEL DRUG METADATA:\nDrug Name: %s\nGeneric Name: %s\nCategory: %s\nDosage: %s\nDescription: %s\nSide Effects: %s\nPrecautions: %s",
                    d.getDrugName(), d.getGenericName(), d.getCategory(), d.getDosage(), d.getDescription(), d.getSideEffects(), d.getPrecautions()
                );
            }
        }

        return null;
    }

    @SuppressWarnings("unchecked")
    public Map<String, Object> getAIStatus() {
        try {
            return restTemplate.getForObject(STATUS_AI_URL, Map.class);
        } catch (Exception e) {
            Map<String, Object> errorMap = new HashMap<>();
            errorMap.put("provider", "Local");
            errorMap.put("status", "FASTAPI_UNAVAILABLE");
            errorMap.put("message", "FastAPI service is not reachable on port 8000.");
            return errorMap;
        }
    }

    private RestTemplate evidenceRestTemplate;

    private synchronized RestTemplate getEvidenceRestTemplate() {
        if (evidenceRestTemplate == null) {
            SimpleClientHttpRequestFactory factory = new SimpleClientHttpRequestFactory();
            factory.setConnectTimeout(2500);
            factory.setReadTimeout(4000);
            evidenceRestTemplate = new RestTemplate(factory);
        }
        return evidenceRestTemplate;
    }

    @SuppressWarnings("unchecked")
    public Map<String, Object> fetchOnlineInteractionEvidence(String drug1, String drug2) {
        try {
            Map<String, String> payload = new HashMap<>();
            payload.put("drug1", drug1);
            payload.put("drug2", drug2);

            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            HttpEntity<Map<String, String>> entity = new HttpEntity<>(payload, headers);

            return getEvidenceRestTemplate().postForObject(INTERACTION_EVIDENCE_URL, entity, Map.class);
        } catch (Exception e) {
            logger.warn("Online interaction evidence fetch failed: {}", e.getMessage());
            return null;
        }
    }

    private ChatDTOResponse createErrorResponse(String errorMsg) {
        ChatDTOResponse resp = new ChatDTOResponse();
        resp.setSuccess(false);
        resp.setProvider("Local");
        resp.setStatus("LOCAL_MODEL_INFERENCE_ERROR");
        resp.setMessage(errorMsg);
        resp.setDisclaimer("AI-generated educational information. Consult a qualified healthcare professional for medical advice.");
        return resp;
    }

    public String explainDrug(DrugAIRequest request) {
        try {
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            HttpEntity<DrugAIRequest> entity = new HttpEntity<>(request, headers);

            DrugAIResponse response = restTemplate.postForObject(DRUG_EXPLAIN_URL, entity, DrugAIResponse.class);

            if (response == null || response.getExplanation() == null) {
                return "No explanation generated by MedIntel AI.";
            }

            return response.getExplanation();
        } catch (Exception e) {
            logger.error("Error communicating with AI FastAPI service for drug explanation: {}", e.getMessage());
            return "MedIntel AI Service is currently unavailable. Please verify FastAPI (port 8000) is running.";
        }
    }

    public String explainInteraction(InteractionAIRequest request) {
        try {
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            HttpEntity<InteractionAIRequest> entity = new HttpEntity<>(request, headers);

            InteractionAIResponse response = restTemplate.postForObject(INTERACTION_AI_URL, entity, InteractionAIResponse.class);

            if (response == null || response.getExplanation() == null) {
                return "No interaction explanation generated by MedIntel AI.";
            }

            return response.getExplanation();
        } catch (Exception e) {
            logger.error("Error communicating with AI FastAPI service for interaction explanation: {}", e.getMessage());
            return "MedIntel AI Service is currently unavailable. Please verify that FastAPI (port 8000) is online.";
        }
    }
}