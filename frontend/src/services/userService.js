import api from "./api";

export const getUserById = async (id) => {
  const response = await api.get(`/api/users/${id}`);
  return response.data;
};

export const getUserByEmail = async (email) => {
  const response = await api.get("/api/users/email", {
    params: {
      email,
    },
  });

  return response.data;
};

export const updateUser = async (id, userData) => {
  const response = await api.put(`/api/users/${id}`, userData);
  return response.data;
};

export const changePassword = async (passwordData) => {
  const response = await api.post("/api/users/change-password", passwordData);
  return response.data;
};