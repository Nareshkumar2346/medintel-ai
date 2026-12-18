package com.medintel.backend.security;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.lang.reflect.Field;

import org.junit.jupiter.api.Test;

import com.medintel.backend.util.JwtService;

public class SecurityHardeningTests {

    @Test
    public void testJwtRejectsTooShortSecret() throws Exception {
        JwtService jwtService = new JwtService();
        Field secretField = JwtService.class.getDeclaredField("secretKey");
        secretField.setAccessible(true);
        secretField.set(jwtService, "short_secret_key");

        IllegalStateException ex = assertThrows(IllegalStateException.class, jwtService::validateSecret);
        assertTrue(ex.getMessage().contains("JWT Secret is too short"));
    }

    @Test
    public void testJwtAcceptsStrongSecret() throws Exception {
        JwtService jwtService = new JwtService();
        Field secretField = JwtService.class.getDeclaredField("secretKey");
        secretField.setAccessible(true);
        secretField.set(jwtService, "a_very_strong_production_ready_secret_key_exceeding_256_bits_length");

        Field expField = JwtService.class.getDeclaredField("jwtExpiration");
        expField.setAccessible(true);
        expField.set(jwtService, 3600000L);

        assertDoesNotThrow(jwtService::validateSecret);

        String token = jwtService.generateToken("user@medintel.test", "USER");
        assertTrue(jwtService.validateToken(token, "user@medintel.test"));
    }

    @Test
    public void testJwtRejectsDefaultSecretInProductionProfile() throws Exception {
        JwtService jwtService = new JwtService();
        Field secretField = JwtService.class.getDeclaredField("secretKey");
        secretField.setAccessible(true);
        secretField.set(jwtService, "medintel_super_secret_key_for_jwt_authentication_2026_secure");

        String previousProfile = System.getProperty("spring.profiles.active");
        try {
            System.setProperty("spring.profiles.active", "prod");
            IllegalStateException ex = assertThrows(IllegalStateException.class, jwtService::validateSecret);
            assertTrue(ex.getMessage().contains("Default development JWT secret cannot be used in production profile"));
        } finally {
            if (previousProfile != null) {
                System.setProperty("spring.profiles.active", previousProfile);
            } else {
                System.clearProperty("spring.profiles.active");
            }
        }
    }
}
