import api from "./api";

export const askAI = async (question) => {
  const response = await api.post("/api/ai/ask", {
    question,
  });
  return response.data;
};

export const chatAI = async (message, conversationId = "default") => {
  const response = await api.post("/api/ai/chat", {
    message,
    conversationId,
  });
  return response.data;
};

export const getAIStatus = async () => {
  const response = await api.get("/api/ai/status");
  return response.data;
};