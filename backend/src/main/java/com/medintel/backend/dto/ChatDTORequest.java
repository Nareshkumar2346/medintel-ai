package com.medintel.backend.dto;

import java.util.List;
import java.util.Map;

public class ChatDTORequest {
    private String message;
    private String conversationId;
    private String verifiedContext;
    private List<Map<String, String>> sources;

    public ChatDTORequest() {}

    public ChatDTORequest(String message, String conversationId) {
        this.message = message;
        this.conversationId = conversationId;
    }

    public String getMessage() {
        return message;
    }

    public void setMessage(String message) {
        this.message = message;
    }

    public String getConversationId() {
        return conversationId;
    }

    public void setConversationId(String conversationId) {
        this.conversationId = conversationId;
    }

    public String getVerifiedContext() {
        return verifiedContext;
    }

    public void setVerifiedContext(String verifiedContext) {
        this.verifiedContext = verifiedContext;
    }

    public List<Map<String, String>> getSources() {
        return sources;
    }

    public void setSources(List<Map<String, String>> sources) {
        this.sources = sources;
    }
}
