package com.medintel.backend.dto;

public class InteractionRequest {

    private String drug1;
    private String drug2;
    private String drugA;
    private String drugB;

    public InteractionRequest() {
    }

    public String getDrug1() {
        return drug1 != null ? drug1 : drugA;
    }

    public void setDrug1(String drug1) {
        this.drug1 = drug1;
    }

    public String getDrug2() {
        return drug2 != null ? drug2 : drugB;
    }

    public void setDrug2(String drug2) {
        this.drug2 = drug2;
    }

    public String getDrugA() {
        return drugA != null ? drugA : drug1;
    }

    public void setDrugA(String drugA) {
        this.drugA = drugA;
    }

    public String getDrugB() {
        return drugB != null ? drugB : drug2;
    }

    public void setDrugB(String drugB) {
        this.drugB = drugB;
    }
}
