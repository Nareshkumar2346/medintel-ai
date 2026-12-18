package com.medintel.backend.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.medintel.backend.entity.AuditLog;
import com.medintel.backend.repository.AuditLogRepository;
import com.medintel.backend.response.ApiResponse;

import io.swagger.v3.oas.annotations.security.SecurityRequirement;

@RestController
@RequestMapping("/api/admin/audit")
@SecurityRequirement(name = "bearerAuth")
public class AuditLogController {

    @Autowired
    private AuditLogRepository auditLogRepository;

    @GetMapping
    public ResponseEntity<ApiResponse<List<AuditLog>>> getAuditLogs() {
        List<AuditLog> logs = auditLogRepository.findTop50ByOrderByTimestampDesc();

        // If empty, return initial system audit log entry
        if (logs.isEmpty()) {
            AuditLog init = new AuditLog("SYSTEM_INIT", "SYSTEM", "MedIntel Security Audit Logging initialized.");
            auditLogRepository.save(init);
            logs = List.of(init);
        }

        return ResponseEntity.ok(new ApiResponse<>(true, "Audit logs retrieved successfully", logs));
    }
}
