package com.medintel.backend.dto;

import java.util.List;
import java.util.Map;
import com.medintel.backend.entity.DrugInteraction;

public class InteractionCheckResultDTO {
    private String statusState;
    private boolean interactionFound;
    private String message;
    private String warningNote;
    private String drug1;
    private String drug2;
    private String missingDrugName;
    private DrugInteraction interaction;
    private String sourceSupportedSeverity;
    private List<String> findings;
    private List<String> warnings;
    private String limitations;
    private List<Map<String, Object>> onlineSources;
    private List<Map<String, Object>> sourcesConsulted;
    private String retrievedAt;
    private Map<String, Object> internalDatasetComparison;

    public InteractionCheckResultDTO() {}

    public String getStatusState() { return statusState; }
    public void setStatusState(String statusState) { this.statusState = statusState; }

    public boolean isInteractionFound() { return interactionFound; }
    public void setInteractionFound(boolean interactionFound) { this.interactionFound = interactionFound; }

    public String getMessage() { return message; }
    public void setMessage(String message) { this.message = message; }

    public String getWarningNote() { return warningNote; }
    public void setWarningNote(String warningNote) { this.warningNote = warningNote; }

    public String getDrug1() { return drug1; }
    public void setDrug1(String drug1) { this.drug1 = drug1; }

    public String getDrug2() { return drug2; }
    public void setDrug2(String drug2) { this.drug2 = drug2; }

    public String getMissingDrugName() { return missingDrugName; }
    public void setMissingDrugName(String missingDrugName) { this.missingDrugName = missingDrugName; }

    public DrugInteraction getInteraction() { return interaction; }
    public void setInteraction(DrugInteraction interaction) { this.interaction = interaction; }

    public String getSourceSupportedSeverity() { return sourceSupportedSeverity; }
    public void setSourceSupportedSeverity(String sourceSupportedSeverity) { this.sourceSupportedSeverity = sourceSupportedSeverity; }

    public List<String> getFindings() { return findings; }
    public void setFindings(List<String> findings) { this.findings = findings; }

    public List<String> getWarnings() { return warnings; }
    public void setWarnings(List<String> warnings) { this.warnings = warnings; }

    public String getLimitations() { return limitations; }
    public void setLimitations(String limitations) { this.limitations = limitations; }

    public List<Map<String, Object>> getOnlineSources() { return onlineSources; }
    public void setOnlineSources(List<Map<String, Object>> onlineSources) { this.onlineSources = onlineSources; }

    public List<Map<String, Object>> getSourcesConsulted() { return sourcesConsulted; }
    public void setSourcesConsulted(List<Map<String, Object>> sourcesConsulted) { this.sourcesConsulted = sourcesConsulted; }

    public String getRetrievedAt() { return retrievedAt; }
    public void setRetrievedAt(String retrievedAt) { this.retrievedAt = retrievedAt; }

    public Map<String, Object> getInternalDatasetComparison() { return internalDatasetComparison; }
    public void setInternalDatasetComparison(Map<String, Object> internalDatasetComparison) { this.internalDatasetComparison = internalDatasetComparison; }
}
