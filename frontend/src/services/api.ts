import axios from 'axios';
import {
  User,
  Loan,
  LoanSummaryStats,
  SettlementAnalysisResponse,
  NegotiationDocument,
  RepaymentRecord,
  DashboardSummary,
  DashboardCharts
} from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to attach JWT token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor to handle session expiration
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      // Clear token if expired or unauthorized
      if (window.location.pathname !== '/login' && window.location.pathname !== '/register') {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

// API Service Functions
export const api = {
  // Auth
  auth: {
    register: (data: any) => apiClient.post<{ access_token: string; user: User }>('/auth/register', data),
    login: (data: any) => apiClient.post<{ access_token: string; user: User }>('/auth/login', data),
    getMe: () => apiClient.get<User>('/auth/me'),
    updateProfile: (data: Partial<User>) => apiClient.put<User>('/auth/profile', data),
    changePassword: (data: { current_password: string; new_password: string }) =>
      apiClient.post<{ message: string }>('/auth/change-password', data),
  },

  // Loans
  loans: {
    getAll: (params?: { search?: string; status?: string; loan_type?: string; sort_by?: string; sort_order?: string }) =>
      apiClient.get<Loan[]>('/loans', { params }),
    getStats: () => apiClient.get<LoanSummaryStats>('/loans/summary/stats'),
    getById: (id: number) => apiClient.get<Loan>(`/loans/${id}`),
    create: (data: Partial<Loan>) => apiClient.post<Loan>('/loans', data),
    update: (id: number, data: Partial<Loan>) => apiClient.put<Loan>(`/loans/${id}`, data),
    delete: (id: number) => apiClient.delete<{ message: string; loan_id: number }>(`/loans/${id}`),
  },

  // Settlement Advisor
  settlement: {
    runAnalysis: (data: any) => apiClient.post<SettlementAnalysisResponse>('/analysis/settlement', data),
    getHistory: () => apiClient.get<SettlementAnalysisResponse[]>('/analysis/history'),
    getById: (id: number) => apiClient.get<SettlementAnalysisResponse>(`/analysis/${id}`),
    delete: (id: number) => apiClient.delete<{ message: string; id: number }>(`/analysis/${id}`),
  },

  // Negotiation Letters
  negotiation: {
    generate: (data: any) => apiClient.post<NegotiationDocument>('/negotiation/generate', data),
    getHistory: () => apiClient.get<NegotiationDocument[]>('/negotiation/history'),
    getById: (id: number) => apiClient.get<NegotiationDocument>(`/negotiation/${id}`),
    update: (id: number, data: { subject: string; content: string; change_summary?: string }) =>
      apiClient.put<NegotiationDocument>(`/negotiation/${id}`, data),
    regenerate: (id: number, tone: string) =>
      apiClient.post<NegotiationDocument>(`/negotiation/${id}/regenerate`, null, { params: { tone } }),
    delete: (id: number) => apiClient.delete<{ message: string; id: number }>(`/negotiation/${id}`),
  },

  // Repayments
  repayments: {
    record: (data: { loan_id: number; payment_type: string; amount_paid: number; payment_date: string; reference_number?: string; notes?: string }) =>
      apiClient.post<RepaymentRecord>('/repayments', data),
    getAll: () => apiClient.get<RepaymentRecord[]>('/repayments'),
    delete: (id: number) => apiClient.delete<{ message: string; id: number }>(`/repayments/${id}`),
  },

  // Dashboard
  dashboard: {
    getSummary: () => apiClient.get<DashboardSummary>('/dashboard/summary'),
    getCharts: () => apiClient.get<DashboardCharts>('/dashboard/charts'),
  },
};
