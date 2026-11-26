import React, { useState, useEffect } from 'react';
import { Modal } from '../common/Modal';
import { Button } from '../common/Button';
import { Loan } from '../../types';

interface LoanFormModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSave: (loanData: Partial<Loan>) => Promise<void>;
  initialData?: Loan | null;
}

export const LoanFormModal: React.FC<LoanFormModalProps> = ({
  isOpen,
  onClose,
  onSave,
  initialData,
}) => {
  const [formData, setFormData] = useState({
    lender_name: '',
    loan_type: 'Personal Loan',
    account_reference: '',
    original_amount: '',
    outstanding_balance: '',
    monthly_emi: '',
    interest_rate: '',
    overdue_days: '0',
    missed_installments_amount: '0',
    start_date: '',
    next_due_date: '',
    status: 'Active',
    notes: '',
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (initialData) {
      setFormData({
        lender_name: initialData.lender_name || '',
        loan_type: initialData.loan_type || 'Personal Loan',
        account_reference: initialData.account_reference || '',
        original_amount: initialData.original_amount?.toString() || '',
        outstanding_balance: initialData.outstanding_balance?.toString() || '',
        monthly_emi: initialData.monthly_emi?.toString() || '',
        interest_rate: initialData.interest_rate?.toString() || '',
        overdue_days: initialData.overdue_days?.toString() || '0',
        missed_installments_amount: initialData.missed_installments_amount?.toString() || '0',
        start_date: initialData.start_date || '',
        next_due_date: initialData.next_due_date || '',
        status: initialData.status || 'Active',
        notes: initialData.notes || '',
      });
    } else {
      setFormData({
        lender_name: '',
        loan_type: 'Personal Loan',
        account_reference: '',
        original_amount: '',
        outstanding_balance: '',
        monthly_emi: '',
        interest_rate: '',
        overdue_days: '0',
        missed_installments_amount: '0',
        start_date: '',
        next_due_date: '',
        status: 'Active',
        notes: '',
      });
    }
    setError(null);
  }, [initialData, isOpen]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    if (!formData.lender_name.trim()) {
      setError('Lender name is required.');
      return;
    }
    if (!formData.account_reference.trim()) {
      setError('Account reference number is required.');
      return;
    }
    const orig = parseFloat(formData.original_amount);
    const out = parseFloat(formData.outstanding_balance);
    if (isNaN(orig) || orig < 0) {
      setError('Please provide a valid original loan amount.');
      return;
    }
    if (isNaN(out) || out < 0) {
      setError('Please provide a valid outstanding balance.');
      return;
    }

    try {
      setLoading(true);
      await onSave({
        lender_name: formData.lender_name.trim(),
        loan_type: formData.loan_type,
        account_reference: formData.account_reference.trim(),
        original_amount: orig,
        outstanding_balance: out,
        monthly_emi: parseFloat(formData.monthly_emi) || 0,
        interest_rate: parseFloat(formData.interest_rate) || 0,
        overdue_days: parseInt(formData.overdue_days, 10) || 0,
        missed_installments_amount: parseFloat(formData.missed_installments_amount) || 0,
        start_date: formData.start_date || undefined,
        next_due_date: formData.next_due_date || undefined,
        status: formData.status,
        notes: formData.notes.trim() || undefined,
      });
      onClose();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to save loan information.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title={initialData ? 'Edit Loan Account' : 'Add New Loan Record'}
      description="Enter verified loan terms and balances as reported on your official statements."
      maxWidth="xl"
    >
      <form onSubmit={handleSubmit} className="space-y-4">
        {error && (
          <div className="rounded-lg bg-rose-50 p-3 text-xs text-rose-700 border border-rose-200">
            {error}
          </div>
        )}

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Lender / Financial Institution *</label>
            <input
              type="text"
              required
              placeholder="e.g. Chase Bank, HDFC, Wells Fargo"
              value={formData.lender_name}
              onChange={(e) => setFormData({ ...formData, lender_name: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Loan Category *</label>
            <select
              value={formData.loan_type}
              onChange={(e) => setFormData({ ...formData, loan_type: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500 bg-white"
            >
              <option value="Personal Loan">Personal Loan (Unsecured)</option>
              <option value="Credit Card">Credit Card Debt</option>
              <option value="Home Loan">Home Mortgage</option>
              <option value="Auto Loan">Automobile Loan</option>
              <option value="Education Loan">Education / Student Loan</option>
              <option value="Medical Loan">Medical / Emergency Debt</option>
              <option value="Business Loan">Small Business Loan</option>
              <option value="Other">Other Facility</option>
            </select>
          </div>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">
              Account Reference Number *
            </label>
            <input
              type="text"
              required
              placeholder="e.g. LN-98441234 (will be masked in lists)"
              value={formData.account_reference}
              onChange={(e) => setFormData({ ...formData, account_reference: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Account Status</label>
            <select
              value={formData.status}
              onChange={(e) => setFormData({ ...formData, status: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500 bg-white"
            >
              <option value="Active">Active (Current / Good Standing)</option>
              <option value="Overdue">Overdue (Delinquent)</option>
              <option value="Critical Default">Critical Default (NPA / Legal Notice)</option>
              <option value="In Negotiation">In Negotiation (Settlement Proposed)</option>
              <option value="Settled">Settled (Compromised Agreement)</option>
              <option value="Closed">Closed (Paid in Full)</option>
            </select>
          </div>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Original Borrowed ($) *</label>
            <input
              type="number"
              step="0.01"
              min="0"
              required
              placeholder="0.00"
              value={formData.original_amount}
              onChange={(e) => setFormData({ ...formData, original_amount: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Current Outstanding ($) *</label>
            <input
              type="number"
              step="0.01"
              min="0"
              required
              placeholder="0.00"
              value={formData.outstanding_balance}
              onChange={(e) => setFormData({ ...formData, outstanding_balance: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Monthly EMI ($)</label>
            <input
              type="number"
              step="0.01"
              min="0"
              placeholder="0.00"
              value={formData.monthly_emi}
              onChange={(e) => setFormData({ ...formData, monthly_emi: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Interest Rate (% p.a.)</label>
            <input
              type="number"
              step="0.1"
              min="0"
              placeholder="e.g. 15.5"
              value={formData.interest_rate}
              onChange={(e) => setFormData({ ...formData, interest_rate: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Days Overdue</label>
            <input
              type="number"
              min="0"
              placeholder="0"
              value={formData.overdue_days}
              onChange={(e) => setFormData({ ...formData, overdue_days: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Missed Installments ($)</label>
            <input
              type="number"
              step="0.01"
              min="0"
              placeholder="0.00"
              value={formData.missed_installments_amount}
              onChange={(e) => setFormData({ ...formData, missed_installments_amount: e.target.value })}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>
        </div>

        <div>
          <label className="block text-xs font-semibold text-slate-700 mb-1">Additional Notes / Hardship Context</label>
          <textarea
            rows={2}
            placeholder="e.g. Job transition in June, collection agency calls since August"
            value={formData.notes}
            onChange={(e) => setFormData({ ...formData, notes: e.target.value })}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
          />
        </div>

        <div className="flex justify-end gap-3 pt-3 border-t border-slate-100">
          <Button type="button" variant="outline" onClick={onClose} disabled={loading}>
            Cancel
          </Button>
          <Button type="submit" loading={loading}>
            {initialData ? 'Update Loan Record' : 'Save Loan Record'}
          </Button>
        </div>
      </form>
    </Modal>
  );
};
