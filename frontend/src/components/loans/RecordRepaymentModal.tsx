import React, { useState } from 'react';
import { Modal } from '../common/Modal';
import { Button } from '../common/Button';
import { Loan } from '../../types';

interface RecordRepaymentModalProps {
  isOpen: boolean;
  onClose: () => void;
  onRecord: (data: {
    loan_id: number;
    payment_type: string;
    amount_paid: number;
    payment_date: string;
    reference_number?: string;
    notes?: string;
  }) => Promise<void>;
  loan: Loan | null;
}

export const RecordRepaymentModal: React.FC<RecordRepaymentModalProps> = ({
  isOpen,
  onClose,
  onRecord,
  loan,
}) => {
  const [paymentType, setPaymentType] = useState('Regular EMI');
  const [amountPaid, setAmountPaid] = useState('');
  const [paymentDate, setPaymentDate] = useState(() => new Date().toISOString().split('T')[0]);
  const [referenceNumber, setReferenceNumber] = useState('');
  const [notes, setNotes] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  if (!loan) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    const amt = parseFloat(amountPaid);
    if (isNaN(amt) || amt <= 0) {
      setError('Please enter a valid payment amount greater than zero.');
      return;
    }

    try {
      setLoading(true);
      await onRecord({
        loan_id: loan.id,
        payment_type: paymentType,
        amount_paid: amt,
        payment_date: paymentDate,
        reference_number: referenceNumber.trim() || undefined,
        notes: notes.trim() || undefined,
      });
      onClose();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to record repayment.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title="Record Payment / Settlement Transaction"
      description={`Record an actual payment made to ${loan.lender_name} (${loan.masked_account_reference}).`}
      maxWidth="md"
    >
      <form onSubmit={handleSubmit} className="space-y-4">
        {error && (
          <div className="rounded-lg bg-rose-50 p-3 text-xs text-rose-700 border border-rose-200">
            {error}
          </div>
        )}

        <div className="rounded-xl bg-slate-50 p-3.5 border border-slate-200 text-xs">
          <div className="flex justify-between items-center text-slate-600 mb-1">
            <span>Current Outstanding Balance:</span>
            <span className="font-bold text-slate-900">${loan.outstanding_balance.toLocaleString()}</span>
          </div>
          <div className="flex justify-between items-center text-slate-600">
            <span>Scheduled Monthly EMI:</span>
            <span className="font-semibold text-slate-800">${loan.monthly_emi.toLocaleString()}</span>
          </div>
        </div>

        <div>
          <label className="block text-xs font-semibold text-slate-700 mb-1">Payment Classification *</label>
          <select
            value={paymentType}
            onChange={(e) => setPaymentType(e.target.value)}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500 bg-white"
          >
            <option value="Regular EMI">Regular Monthly EMI Installment</option>
            <option value="Settlement Lump Sum">Agreed Full & Final Settlement (Lump Sum)</option>
            <option value="Partial Hardship Settlement">Partial Settlement Installment</option>
            <option value="Principal Prepayment">Extra Principal Reduction</option>
            <option value="Penalty / Fee Clearance">Fee / Charges Clearance</option>
          </select>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Amount Paid ($) *</label>
            <input
              type="number"
              step="0.01"
              min="0.01"
              required
              placeholder="0.00"
              value={amountPaid}
              onChange={(e) => setAmountPaid(e.target.value)}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Payment Date *</label>
            <input
              type="date"
              required
              value={paymentDate}
              onChange={(e) => setPaymentDate(e.target.value)}
              className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>
        </div>

        <div>
          <label className="block text-xs font-semibold text-slate-700 mb-1">Bank UTR / Transaction Reference</label>
          <input
            type="text"
            placeholder="e.g. UTR-987654321, Cheque #00124"
            value={referenceNumber}
            onChange={(e) => setReferenceNumber(e.target.value)}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
          />
        </div>

        <div>
          <label className="block text-xs font-semibold text-slate-700 mb-1">Notes / Written Confirmation Details</label>
          <textarea
            rows={2}
            placeholder="e.g. Verified with loan manager Ms. Smith; No Dues certificate expected in 15 days."
            value={notes}
            onChange={(e) => setNotes(e.target.value)}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
          />
        </div>

        <div className="flex justify-end gap-3 pt-2">
          <Button type="button" variant="outline" onClick={onClose} disabled={loading}>
            Cancel
          </Button>
          <Button type="submit" loading={loading}>
            Confirm & Update Balance
          </Button>
        </div>
      </form>
    </Modal>
  );
};
