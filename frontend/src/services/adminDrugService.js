import api from "./api";

export const getAdminStats = async () => {
  const response = await api.get("/api/admin/stats");
  return response.data;
};

export const getAdminDrugs = async () => {
  const response = await api.get("/api/admin/drugs");
  return response.data;
};

export const getAdminDrugById = async (id) => {
  const response = await api.get(`/api/admin/drugs/${id}`);
  return response.data;
};

export const addAdminDrug = async (drugData) => {
  const response = await api.post("/api/admin/drugs", drugData);
  return response.data;
};

export const updateAdminDrug = async (id, drugData) => {
  const response = await api.put(`/api/admin/drugs/${id}`, drugData);
  return response.data;
};

export const deleteAdminDrug = async (id) => {
  const response = await api.delete(`/api/admin/drugs/${id}`);
  return response.data;
};
