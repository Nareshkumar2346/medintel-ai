package com.medintel.backend.controller;

import java.util.Map;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import com.medintel.backend.dto.AIRequest;
import com.medintel.backend.dto.ChatDTORequest;
import com.medintel.backend.dto.ChatDTOResponse;
import com.medintel.backend.response.ApiResponse;
import com.medintel.backend.service.AIService;

@RestController
@RequestMapping("/api/ai")
public class AIController {

    @Autowired
    private AIService aiService;

    @PostMapping("/ask")
    public ResponseEntity<ApiResponse<String>> askAI(@RequestBody AIRequest request) {
        String answer = aiService.askAI(request.getQuestion());
        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "AI response generated successfully",
                        answer
                )
        );
    }

    @PostMapping("/chat")
    public ResponseEntity<ChatDTOResponse> chat(@RequestBody ChatDTORequest request) {
        ChatDTOResponse response = aiService.chat(request);
        return ResponseEntity.ok(response);
    }

    @GetMapping("/status")
    public ResponseEntity<Map<String, Object>> getStatus() {
        Map<String, Object> status = aiService.getAIStatus();
        return ResponseEntity.ok(status);
    }
}