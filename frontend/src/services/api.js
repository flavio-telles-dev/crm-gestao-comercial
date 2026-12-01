
import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

// Envia o token atual em todas as requisições.
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("crm_token");

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => Promise.reject(error)
);

// Guarda automaticamente o token renovado pelo backend.
api.interceptors.response.use(
  (response) => {
    const renewedToken =
      response.headers["x-new-access-token"];

    if (renewedToken) {
      localStorage.setItem("crm_token", renewedToken);
    }

    return response;
  },
  (error) => Promise.reject(error)
);

export default api;
