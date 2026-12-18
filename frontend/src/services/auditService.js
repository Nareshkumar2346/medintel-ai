import api from "./api";

export const getAuditLogs = async () => {
  const response = await api.get("/api/admin/audit");
  return response.data;
};
