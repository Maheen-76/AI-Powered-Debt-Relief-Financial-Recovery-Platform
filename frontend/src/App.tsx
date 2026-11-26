import React, { useState } from 'react';
import { BrowserRouter, Routes, Route, Navigate, useLocation } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import { Navbar } from './components/common/Navbar';
import { Sidebar } from './components/common/Sidebar';

// Pages
import { Login } from './pages/Login';
import { Register } from './pages/Register';
import { Dashboard } from './pages/Dashboard';
import { Loans } from './pages/Loans';
import { LoanDetail } from './pages/LoanDetail';
import { SettlementAdvisor } from './pages/SettlementAdvisor';
import { NegotiationLetters } from './pages/NegotiationLetters';
import { FinancialHealth } from './pages/FinancialHealth';
import { RecoveryHistory } from './pages/RecoveryHistory';
import { ProfileSettings } from './pages/ProfileSettings';

// Protected Route Wrapper
const ProtectedLayout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated, loading } = useAuth();
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const location = useLocation();

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-50">
        <div className="h-9 w-9 animate-spin rounded-full border-4 border-teal-500 border-t-transparent" />
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace state={{ from: location }} />;
  }

  const getPageTitle = (path: string) => {
    if (path.startsWith('/dashboard')) return 'Overview Dashboard';
    if (path.startsWith('/loans/')) return 'Loan Facility Details';
    if (path.startsWith('/loans')) return 'My Loan Portfolio';
    if (path.startsWith('/advisor')) return 'Settlement Advisor';
    if (path.startsWith('/letters')) return 'Negotiation Letters';
    if (path.startsWith('/health')) return 'Financial Health & Ratios';
    if (path.startsWith('/history')) return 'Recovery Audit History';
    if (path.startsWith('/profile')) return 'Profile & Settings';
    return 'Financial Recovery Platform';
  };

  return (
    <div className="flex min-h-screen bg-slate-50 text-slate-900">
      {/* Sidebar */}
      <Sidebar isOpen={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      {/* Main Content Area */}
      <div className="flex flex-1 flex-col overflow-hidden min-w-0">
        <Navbar
          onToggleSidebar={() => setSidebarOpen(!sidebarOpen)}
          pageTitle={getPageTitle(location.pathname)}
        />
        <main className="flex-1 overflow-y-auto p-4 sm:p-6 lg:p-8">
          <div className="mx-auto max-w-7xl">{children}</div>
        </main>
      </div>
    </div>
  );
};

export const App: React.FC = () => {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          {/* Public Routes */}
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          {/* Protected Routes */}
          <Route
            path="/"
            element={
              <ProtectedLayout>
                <Navigate to="/dashboard" replace />
              </ProtectedLayout>
            }
          />
          <Route
            path="/dashboard"
            element={
              <ProtectedLayout>
                <Dashboard />
              </ProtectedLayout>
            }
          />
          <Route
            path="/loans"
            element={
              <ProtectedLayout>
                <Loans />
              </ProtectedLayout>
            }
          />
          <Route
            path="/loans/:id"
            element={
              <ProtectedLayout>
                <LoanDetail />
              </ProtectedLayout>
            }
          />
          <Route
            path="/advisor"
            element={
              <ProtectedLayout>
                <SettlementAdvisor />
              </ProtectedLayout>
            }
          />
          <Route
            path="/letters"
            element={
              <ProtectedLayout>
                <NegotiationLetters />
              </ProtectedLayout>
            }
          />
          <Route
            path="/health"
            element={
              <ProtectedLayout>
                <FinancialHealth />
              </ProtectedLayout>
            }
          />
          <Route
            path="/history"
            element={
              <ProtectedLayout>
                <RecoveryHistory />
              </ProtectedLayout>
            }
          />
          <Route
            path="/profile"
            element={
              <ProtectedLayout>
                <ProfileSettings />
              </ProtectedLayout>
            }
          />

          {/* Catch-all */}
          <Route path="*" element={<Navigate to="/dashboard" replace />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
};

export default App;
