import axios, { AxiosInstance, AxiosError } from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

class APIClient {
    private client: AxiosInstance;
    private token: string | null = null;

    constructor() {
        this.client = axios.create({
            baseURL: API_URL,
            headers: {
                'Content-Type': 'application/json',
            },
        });

        // Load token from localStorage
        if (typeof window !== 'undefined') {
            this.token = localStorage.getItem('access_token');
        }

        // Add token to requests
        this.client.interceptors.request.use((config) => {
            if (this.token) {
                config.headers.Authorization = `Bearer ${this.token}`;
            }
            return config;
        });

        // Handle errors
        this.client.interceptors.response.use(
            (response) => response,
            (error: AxiosError) => {
                if (error.response?.status === 401) {
                    // Handle unauthorized
                    localStorage.removeItem('access_token');
                    window.location.href = '/login';
                }
                return Promise.reject(error);
            }
        );
    }

    setToken(token: string) {
        this.token = token;
        localStorage.setItem('access_token', token);
    }

    removeToken() {
        this.token = null;
        localStorage.removeItem('access_token');
    }

    // Auth endpoints
    async register(email: string, username: string, password: string, fullName?: string) {
        const response = await this.client.post('/auth/register', {
            email,
            username,
            password,
            full_name: fullName,
        });
        return response.data;
    }

    async login(email: string, password: string) {
        const response = await this.client.post('/auth/login', {
            email,
            password,
        });
        return response.data;
    }

    async getCurrentUser() {
        const response = await this.client.get('/auth/me');
        return response.data;
    }

    // Transaction endpoints
    async createTransaction(transaction: any) {
        const response = await this.client.post('/transactions', transaction);
        return response.data;
    }

    async getTransactions(skip = 0, limit = 100, filters?: any) {
        const response = await this.client.get('/transactions', {
            params: { skip, limit, ...filters },
        });
        return response.data;
    }

    async getTransaction(id: number) {
        const response = await this.client.get(`/transactions/${id}`);
        return response.data;
    }

    async updateTransaction(id: number, data: any) {
        const response = await this.client.put(`/transactions/${id}`, data);
        return response.data;
    }

    async deleteTransaction(id: number) {
        await this.client.delete(`/transactions/${id}`);
    }

    async checkTransactionAnomaly(id: number) {
        const response = await this.client.get(`/transactions/${id}/anomaly-check`);
        return response.data;
    }

    async getExpenseAnalytics(days = 30) {
        const response = await this.client.get('/transactions/analytics/overview', {
            params: { days },
        });
        return response.data;
    }

    // Budget endpoints
    async createBudget(budget: any) {
        const response = await this.client.post('/budgets', budget);
        return response.data;
    }

    async getBudgets(month?: string) {
        const response = await this.client.get('/budgets', {
            params: { month },
        });
        return response.data;
    }

    async getBudget(id: number) {
        const response = await this.client.get(`/budgets/${id}`);
        return response.data;
    }

    async updateBudget(id: number, data: any) {
        const response = await this.client.put(`/budgets/${id}`, data);
        return response.data;
    }

    async deleteBudget(id: number) {
        await this.client.delete(`/budgets/${id}`);
    }

    async getBudgetStatus(id: number) {
        const response = await this.client.get(`/budgets/${id}/status`);
        return response.data;
    }

    // Chat endpoints
    async sendMessage(message: string, conversationHistory?: any[]) {
        const response = await this.client.post('/chat/message', {
            message,
            conversation_history: conversationHistory,
        });
        return response.data;
    }

    async getSuggestions() {
        const response = await this.client.get('/chat/suggestions');
        return response.data;
    }

    async generateInsights() {
        const response = await this.client.post('/chat/insights');
        return response.data;
    }
}

export const apiClient = new APIClient();
