import { useFinanceStore } from '@/lib/store';
import { apiClient } from '@/lib/api-client';

export const useTransactions = () => {
    const { transactions, setTransactions, isLoading, setLoading } = useFinanceStore();

    const fetchTransactions = async (filters?: any) => {
        setLoading(true);
        try {
            const data = await apiClient.getTransactions(0, 100, filters);
            setTransactions(data.items);
            return data;
        } catch (error) {
            console.error('Failed to fetch transactions:', error);
            throw error;
        } finally {
            setLoading(false);
        }
    };

    const addTransaction = async (transaction: any) => {
        try {
            const newTransaction = await apiClient.createTransaction(transaction);
            setTransactions([newTransaction, ...transactions]);
            return newTransaction;
        } catch (error) {
            console.error('Failed to add transaction:', error);
            throw error;
        }
    };

    const updateTransaction = async (id: number, data: any) => {
        try {
            const updated = await apiClient.updateTransaction(id, data);
            setTransactions(transactions.map((t) => (t.id === id ? updated : t)));
            return updated;
        } catch (error) {
            console.error('Failed to update transaction:', error);
            throw error;
        }
    };

    const deleteTransaction = async (id: number) => {
        try {
            await apiClient.deleteTransaction(id);
            setTransactions(transactions.filter((t) => t.id !== id));
        } catch (error) {
            console.error('Failed to delete transaction:', error);
            throw error;
        }
    };

    return { transactions, isLoading, fetchTransactions, addTransaction, updateTransaction, deleteTransaction };
};
