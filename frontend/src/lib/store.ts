import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface User {
    id: number;
    email: string;
    username: string;
    full_name?: string;
    is_active: boolean;
}

interface AuthState {
    user: User | null;
    token: string | null;
    isLoading: boolean;
    error: string | null;
    setUser: (user: User | null) => void;
    setToken: (token: string) => void;
    setLoading: (loading: boolean) => void;
    setError: (error: string | null) => void;
    logout: () => void;
}

export const useAuthStore = create<AuthState>()(
    persist(
        (set) => ({
            user: null,
            token: null,
            isLoading: false,
            error: null,
            setUser: (user) => set({ user }),
            setToken: (token) => set({ token }),
            setLoading: (loading) => set({ isLoading: loading }),
            setError: (error) => set({ error }),
            logout: () => set({ user: null, token: null }),
        }),
        {
            name: 'auth-storage',
        }
    )
);

interface Transaction {
    id: number;
    amount: number;
    category: string;
    description?: string;
    merchant?: string;
    transaction_date: string;
    is_anomaly: boolean;
    anomaly_score: number;
    ai_categorized: boolean;
}

interface FinanceState {
    transactions: Transaction[];
    budgets: any[];
    isLoading: boolean;
    setTransactions: (transactions: Transaction[]) => void;
    setBudgets: (budgets: any[]) => void;
    setLoading: (loading: boolean) => void;
}

export const useFinanceStore = create<FinanceState>((set) => ({
    transactions: [],
    budgets: [],
    isLoading: false,
    setTransactions: (transactions) => set({ transactions }),
    setBudgets: (budgets) => set({ budgets }),
    setLoading: (loading) => set({ isLoading: loading }),
}));
