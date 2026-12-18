import api from "./api";

export const loginUser = async (loginData) => {
  const response = await api.post("/api/auth/login", loginData);
  return response.data;
};

export const registerUser = async (registerData) => {
  const response = await api.post("/api/auth/register", registerData);
  return response.data;
};

export const getUserByEmail = async (email) => {
  const response = await api.get(`/api/users/email?email=${encodeURIComponent(email)}`);
  return response.data;
};

export const updateUserProfile = async (id, profileData) => {
  const response = await api.put(`/api/users/${id}`, profileData);
  return response.data;
};

export const changeUserPassword = async (passwordData) => {
  const response = await api.post("/api/users/change-password", passwordData);
  return response.data;
};