package com.medintel.backend.entity;

import java.time.LocalDateTime;
import jakarta.persistence.*;
import jakarta.validation.constraints.NotBlank;

@Entity
@Table(name = "drug_interactions")
public class DrugInteraction {

	@Id
	@GeneratedValue(strategy = GenerationType.IDENTITY)
	private Long id;

	@NotBlank(message = "Drug 1 is required")
	@Column(nullable = false)
	private String drug1;

	@NotBlank(message = "Drug 2 is required")
	@Column(nullable = false)
	private String drug2;

	@NotBlank(message = "Severity is required")
	@Column(nullable = false)
	private String severity;

	@NotBlank(message = "Interaction is required")
	@Column(length = 1000)
	private String interaction;

	@NotBlank(message = "Recommendation is required")
	@Column(length = 1000)
	private String recommendation;

	private LocalDateTime createdAt;
	private String source;

	private String drug1Normalized;
	private String drug2Normalized;
	private String drugPairKey;

	private Long drug1Id;
	private Long drug2Id;
	private String mechanism;
	private String evidenceLevel;
	private Long sourceId;
	private Long datasetVersionId;
	private LocalDateTime verifiedAt;

	public DrugInteraction() {
		this.createdAt = LocalDateTime.now();
	}

	public Long getId() {
		return id;
	}
	public void setId(Long id) {
	    this.id = id;
	}

	public String getDrug1() {
		return drug1;
	}

	public void setDrug1(String drug1) {
		this.drug1 = drug1;
	}

	public String getDrug2() {
		return drug2;
	}

	public void setDrug2(String drug2) {
		this.drug2 = drug2;
	}

	public String getSeverity() {
		return severity;
	}

	public void setSeverity(String severity) {
		this.severity = severity;
	}

	public String getInteraction() {
		return interaction;
	}

	public void setInteraction(String interaction) {
		this.interaction = interaction;
	}

	public String getRecommendation() {
		return recommendation;
	}

	public void setRecommendation(String recommendation) {
		this.recommendation = recommendation;
	}

	public LocalDateTime getCreatedAt() {
		return createdAt;
	}
	public void setCreatedAt(LocalDateTime createdAt) {
	    this.createdAt = createdAt;
	}
	public String getSource() {
	    return source;
	}
	public void setSource(String source) {
	    this.source = source;
	}

	public String getDrug1Normalized() { return drug1Normalized; }
	public void setDrug1Normalized(String drug1Normalized) { this.drug1Normalized = drug1Normalized; }

	public String getDrug2Normalized() { return drug2Normalized; }
	public void setDrug2Normalized(String drug2Normalized) { this.drug2Normalized = drug2Normalized; }

	public String getDrugPairKey() { return drugPairKey; }
	public void setDrugPairKey(String drugPairKey) { this.drugPairKey = drugPairKey; }

	public Long getDrug1Id() { return drug1Id; }
	public void setDrug1Id(Long drug1Id) { this.drug1Id = drug1Id; }

	public Long getDrug2Id() { return drug2Id; }
	public void setDrug2Id(Long drug2Id) { this.drug2Id = drug2Id; }

	public String getMechanism() { return mechanism; }
	public void setMechanism(String mechanism) { this.mechanism = mechanism; }

	public String getEvidenceLevel() { return evidenceLevel; }
	public void setEvidenceLevel(String evidenceLevel) { this.evidenceLevel = evidenceLevel; }

	public Long getSourceId() { return sourceId; }
	public void setSourceId(Long sourceId) { this.sourceId = sourceId; }

	public Long getDatasetVersionId() { return datasetVersionId; }
	public void setDatasetVersionId(Long datasetVersionId) { this.datasetVersionId = datasetVersionId; }

	public LocalDateTime getVerifiedAt() { return verifiedAt; }
	public void setVerifiedAt(LocalDateTime verifiedAt) { this.verifiedAt = verifiedAt; }
}