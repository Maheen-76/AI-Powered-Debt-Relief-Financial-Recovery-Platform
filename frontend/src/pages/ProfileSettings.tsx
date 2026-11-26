import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { api } from '../services/api';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import {
  UserCheck,
  Lock,
  DollarSign,
  ShieldCheck,
  CheckCircle2,
  AlertCircle
} from 'lucide-react';

export const ProfileSettings: React.FC = () => {
  const { user, updateUserProfile } = useAuth();

  // Profile fields
  const [fullName, setFullName] = useState(user?.full_name || '');
  const [phone, setPhone] = useState(user?.phone || '');
  const [monthlyIncome, setMonthlyIncome] = useState(user?.monthly_income?.toString() || '0');
  const [essentialExpenses, setEssentialExpenses] = useState(user?.essential_expenses?.toString() || '0');
  const [currentSavings, setCurrentSavings] = useState(user?.current_savings?.toString() || '0');

  const [profileLoading, setProfileLoading] = useState(false);
  const [profileSuccess, setProfileSuccess] = useState(false);
  const [profileError, setProfileError] = useState<string | null>(null);

  // Change password fields
  const [currentPassword, setCurrentPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [pwLoading, setPwLoading] = useState(false);
  const [pwSuccess, setPwSuccess] = useState(false);
  const [pwError, setPwError] = useState<string | null>(null);

  const handleUpdateProfile = async (e: React.FormEvent) => {
    e.preventDefault();
    setProfileError(null);
    setProfileSuccess(false);

    try {
      setProfileLoading(true);
      await updateUserProfile({
        full_name: fullName.trim(),
        phone: phone.trim() || undefined,
        monthly_income: parseFloat(monthlyIncome) || 0,
        essential_expenses: parseFloat(essentialExpenses) || 0,
        current_savings: parseFloat(currentSavings) || 0,
      });
      setProfileSuccess(true);
      setTimeout(() => setProfileSuccess(false), 4000);
    } catch (err: any) {
      setProfileError(err.response?.data?.detail || 'Failed to update profile parameters.');
    } finally {
      setProfileLoading(false);
    }
  };

  const handleChangePassword = async (e: React.FormEvent) => {
    e.preventDefault();
    setPwError(null);
    setPwSuccess(false);

    if (newPassword !== confirmPassword) {
      setPwError('New passwords do not match.');
      return;
    }
    if (newPassword.length < 6) {
      setPwError('New password must be at least 6 characters.');
      return;
    }

    try {
      setPwLoading(true);
      await api.auth.changePassword({
        current_password: currentPassword,
        new_password: newPassword,
      });
      setPwSuccess(true);
      setCurrentPassword('');
      setNewPassword('');
      setConfirmPassword('');
      setTimeout(() => setPwSuccess(false), 4000);
    } catch (err: any) {
      setPwError(err.response?.data?.detail || 'Password change failed.');
    } finally {
      setPwLoading(false);
    }
  };

  return (
    <div className="space-y-6 max-w-4xl">
      {/* Header */}
      <div>
        <div className="flex items-center gap-2 text-teal-700 text-xs font-bold tracking-wide uppercase mb-1">
          <UserCheck className="h-4 w-4" />
          <span>Account & Financial Defaults</span>
        </div>
        <h2 className="text-xl sm:text-2xl font-bold tracking-tight text-slate-900">
          Profile Settings & Baseline Parameters
        </h2>
        <p className="text-xs text-slate-500 mt-0.5">
          Configure personal details and verified baseline income/expenses used throughout financial models.
        </p>
      </div>

      <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
        {/* Profile Card */}
        <Card title="Borrower Information & Baseline Budget" subtitle="Feeds directly into the Settlement Advisor and Dashboard">
          <form onSubmit={handleUpdateProfile} className="space-y-3.5">
            {profileSuccess && (
              <div className="rounded-lg bg-emerald-50 p-2.5 text-xs text-emerald-800 border border-emerald-200 flex items-center gap-1.5">
                <CheckCircle2 className="h-4 w-4 text-emerald-600 shrink-0" />
                <span>Profile parameters saved successfully.</span>
              </div>
            )}
            {profileError && (
              <div className="rounded-lg bg-rose-50 p-2.5 text-xs text-rose-700 border border-rose-200">
                {profileError}
              </div>
            )}

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Registered Email (Read-Only)</label>
              <input
                type="email"
                disabled
                value={user?.email || ''}
                className="w-full rounded-lg border border-slate-200 py-1.5 px-3 text-xs bg-slate-100 text-slate-500 cursor-not-allowed"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Full Legal Name</label>
              <input
                type="text"
                required
                value={fullName}
                onChange={(e) => setFullName(e.target.value)}
                className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Contact Phone</label>
              <input
                type="text"
                placeholder="+1 (555) 000-0000"
                value={phone}
                onChange={(e) => setPhone(e.target.value)}
                className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
              />
            </div>

            <div className="pt-2 border-t border-slate-100">
              <span className="text-[11px] font-bold text-slate-900 block mb-2">Verified Financial Baseline:</span>
              <div className="space-y-2.5">
                <div>
                  <label className="block text-xs font-medium text-slate-600 mb-1">Monthly Gross Income ($)</label>
                  <input
                    type="number"
                    step="0.01"
                    min="0"
                    value={monthlyIncome}
                    onChange={(e) => setMonthlyIncome(e.target.value)}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-xs font-medium text-slate-600 mb-1">Essential Monthly Living ($)</label>
                  <input
                    type="number"
                    step="0.01"
                    min="0"
                    value={essentialExpenses}
                    onChange={(e) => setEssentialExpenses(e.target.value)}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-xs font-medium text-slate-600 mb-1">Liquid Savings Reserve ($)</label>
                  <input
                    type="number"
                    step="0.01"
                    min="0"
                    value={currentSavings}
                    onChange={(e) => setCurrentSavings(e.target.value)}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
              </div>
            </div>

            <Button type="submit" loading={profileLoading} size="md" className="w-full mt-2">
              Save Profile Updates
            </Button>
          </form>
        </Card>

        {/* Change Password Card */}
        <Card title="Security & Password Management" subtitle="Update authentication credentials for your account">
          <form onSubmit={handleChangePassword} className="space-y-3.5">
            {pwSuccess && (
              <div className="rounded-lg bg-emerald-50 p-2.5 text-xs text-emerald-800 border border-emerald-200 flex items-center gap-1.5">
                <CheckCircle2 className="h-4 w-4 text-emerald-600 shrink-0" />
                <span>Password updated successfully.</span>
              </div>
            )}
            {pwError && (
              <div className="rounded-lg bg-rose-50 p-2.5 text-xs text-rose-700 border border-rose-200">
                {pwError}
              </div>
            )}

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Current Password *</label>
              <input
                type="password"
                required
                placeholder="••••••••"
                value={currentPassword}
                onChange={(e) => setCurrentPassword(e.target.value)}
                className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">New Password (Min. 6 chars) *</label>
              <input
                type="password"
                required
                placeholder="••••••••"
                value={newPassword}
                onChange={(e) => setNewPassword(e.target.value)}
                className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Confirm New Password *</label>
              <input
                type="password"
                required
                placeholder="••••••••"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
              />
            </div>

            <div className="rounded-xl bg-slate-50 p-3 border border-slate-200 text-xs text-slate-600 space-y-1">
              <span className="font-bold text-slate-900 block flex items-center gap-1">
                <ShieldCheck className="h-3.5 w-3.5 text-teal-600" />
                <span>Security Guarantee</span>
              </span>
              <p className="text-[11px] text-slate-500">
                All credentials are encrypted with bcrypt hashing. Passwords are never logged or stored in plaintext.
              </p>
            </div>

            <Button type="submit" loading={pwLoading} variant="secondary" size="md" className="w-full mt-2">
              Update Password
            </Button>
          </form>
        </Card>
      </div>
    </div>
  );
};
