package com.medintel.backend.dto;

public class DrugAIResponse {

    private boolean success;
    private String explanation;

    public DrugAIResponse() {
    }

    public DrugAIResponse(boolean success, String explanation) {
        this.success = success;
        this.explanation = explanation;
    }

    public boolean isSuccess() {
        return success;
    }

    public void setSuccess(boolean success) {
        this.success = success;
    }

    public String getExplanation() {
        return explanation;
    }

    public void setExplanation(String explanation) {
        this.explanation = explanation;
    }
}