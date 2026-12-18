import api from "./api";

export const getUserCabinet = async (email) => {
  const response = await api.get("/api/user-medications", {
    params: { email },
  });
  return response.data;
};

export const addToUserCabinet = async (medicationData) => {
  const response = await api.post("/api/user-medications", medicationData);
  return response.data;
};

export const removeFromUserCabinet = async (id) => {
  const response = await api.delete(`/api/user-medications/${id}`);
  return response.data;
};
