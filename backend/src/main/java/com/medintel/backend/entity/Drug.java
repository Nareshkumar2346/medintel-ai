package com.medintel.backend.entity;

import java.time.LocalDateTime;
import jakarta.persistence.*;
import jakarta.validation.constraints.NotBlank;

@Entity
@Table(name = "drugs")
public class Drug {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @NotBlank(message = "Drug Name is required")
    @Column(nullable = false)
    private String drugName;

    @NotBlank(message = "Generic Name is required")
    private String genericName;

    private String manufacturer;

    @NotBlank(message = "Category is required")
    private String category;

    @NotBlank(message = "Dosage is required")
    private String dosage;

    @Column(length = 1000)
    private String description;

    @Column(length = 1000)
    private String sideEffects;

    @Column(length = 1000)
    private String precautions;

    private String normalizedName;
    private String pubchemCid;
    private String atcCodes;

    private String parentDrugName;
    private String stereochemistry;
    private String canonicalAtc;

    private String brandName;
    private String dosageForm;
    private String route;
    private String strength;
    private String drugStatus = "ACTIVE";
    private String rxcui;

    private LocalDateTime createdAt;

    public Drug() {
        this.createdAt = LocalDateTime.now();
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getDrugName() { return drugName; }
    public void setDrugName(String drugName) { this.drugName = drugName; }

    public String getGenericName() { return genericName; }
    public void setGenericName(String genericName) { this.genericName = genericName; }

    public String getManufacturer() { return manufacturer; }
    public void setManufacturer(String manufacturer) { this.manufacturer = manufacturer; }

    public String getCategory() { return category; }
    public void setCategory(String category) { this.category = category; }

    public String getDosage() { return dosage; }
    public void setDosage(String dosage) { this.dosage = dosage; }

    public String getDescription() { return description; }
    public void setDescription(String description) { this.description = description; }

    public String getSideEffects() { return sideEffects; }
    public void setSideEffects(String sideEffects) { this.sideEffects = sideEffects; }

    public String getPrecautions() { return precautions; }
    public void setPrecautions(String precautions) { this.precautions = precautions; }

    public String getNormalizedName() { return normalizedName; }
    public void setNormalizedName(String normalizedName) { this.normalizedName = normalizedName; }

    public String getPubchemCid() { return pubchemCid; }
    public void setPubchemCid(String pubchemCid) { this.pubchemCid = pubchemCid; }

    public String getAtcCodes() { return atcCodes; }
    public void setAtcCodes(String atcCodes) { this.atcCodes = atcCodes; }

    public String getParentDrugName() { return parentDrugName; }
    public void setParentDrugName(String parentDrugName) { this.parentDrugName = parentDrugName; }

    public String getStereochemistry() { return stereochemistry; }
    public void setStereochemistry(String stereochemistry) { this.stereochemistry = stereochemistry; }

    public String getCanonicalAtc() { return canonicalAtc; }
    public void setCanonicalAtc(String canonicalAtc) { this.canonicalAtc = canonicalAtc; }

    public String getBrandName() { return brandName; }
    public void setBrandName(String brandName) { this.brandName = brandName; }

    public String getDosageForm() { return dosageForm; }
    public void setDosageForm(String dosageForm) { this.dosageForm = dosageForm; }

    public String getRoute() { return route; }
    public void setRoute(String route) { this.route = route; }

    public String getStrength() { return strength; }
    public void setStrength(String strength) { this.strength = strength; }

    public String getDrugStatus() { return drugStatus; }
    public void setDrugStatus(String drugStatus) { this.drugStatus = drugStatus; }

    public String getRxcui() { return rxcui; }
    public void setRxcui(String rxcui) { this.rxcui = rxcui; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }
}