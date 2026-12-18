import api from "./api";

export const searchDrugs = async (name) => {
  const response = await api.get("/api/drugs/search", {
    params: {
      name,
    },
  });

  return response.data;
};

export const getAllDrugs = async () => {
  const response = await api.get("/api/drugs");

  return response.data;
};

export const getDrugNames = async () => {
  const response = await api.get("/api/drugs/names");

  return response.data;
};

export const getDrugById = async (id) => {
  const response = await api.get(`/api/drugs/${id}`);

  return response.data;
};

export const explainDrug = async (id) => {
  const response = await api.get(`/api/drugs/${id}/explain`);

  return response.data;
};