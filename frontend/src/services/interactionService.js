import api from "./api";

export const getAllInteractions = async () => {
  const response = await api.get("/api/interactions");
  return response.data;
};

export const checkDrugInteraction = async (drugA, drugB) => {
  const response = await api.post("/api/interactions/check", {
    drugA,
    drugB,
  });
  return response.data;
};

export const explainDrugInteraction = async (drug1, drug2) => {
  const response = await api.get("/api/interactions/explain", {
    params: { drug1, drug2 },
  });
  return response.data;
};