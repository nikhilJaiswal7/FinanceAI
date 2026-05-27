import { useAuthStore } from '@/lib/store';
import { apiClient } from '@/lib/api-client';
import { useRouter } from 'next/navigation';

export const useAuth = () => {
    const router = useRouter();
    const { user, token, setUser, setToken, logout } = useAuthStore();

    const login = async (email: string, password: string) => {
        try {
            const response = await apiClient.login(email, password);
            setToken(response.access_token);
            setUser(response.user);
            apiClient.setToken(response.access_token);
            router.push('/dashboard');
            return response;
        } catch (error: any) {
            throw error.response?.data?.detail || 'Login failed';
        }
    };

    const register = async (email: string, username: string, password: string, fullName?: string) => {
        try {
            await apiClient.register(email, username, password, fullName);
            return await login(email, password);
        } catch (error: any) {
            throw error.response?.data?.detail || 'Registration failed';
        }
    };

    const handleLogout = () => {
        logout();
        apiClient.removeToken();
        router.push('/login');
    };

    return { user, token, login, register, logout: handleLogout };
};
