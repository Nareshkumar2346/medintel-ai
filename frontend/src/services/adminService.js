import api from "./api";

export const getAllUsers = async () => {
  const response = await api.get("/api/admin/users");

  return response.data;
};

export const getUserById = async (id) => {
  const response = await api.get(`/api/admin/users/${id}`);

  return response.data;
};

export const deleteUser = async (id) => {
  const response = await api.delete(`/api/admin/users/${id}`);

  return response.data;
};