import React from 'react';
import { Modal } from '../common/Modal';
import { Button } from '../common/Button';
import { AlertTriangle } from 'lucide-react';
import { Loan } from '../../types';

interface LoanDeleteModalProps {
  isOpen: boolean;
  onClose: () => void;
  onConfirm: () => Promise<void>;
  loan: Loan | null;
  loading: boolean;
}

export const LoanDeleteModal: React.FC<LoanDeleteModalProps> = ({
  isOpen,
  onClose,
  onConfirm,
  loan,
  loading,
}) => {
  if (!loan) return null;

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title="Confirm Loan Account Deletion"
      maxWidth="md"
    >
      <div className="space-y-4">
        <div className="flex items-start gap-3 rounded-xl bg-rose-50 p-3.5 border border-rose-200">
          <AlertTriangle className="h-5 w-5 text-rose-600 shrink-0 mt-0.5" />
          <div className="text-xs text-rose-800 leading-relaxed">
            <p className="font-semibold text-rose-900 mb-1">
              Are you sure you want to delete this loan record?
            </p>
            <p>
              This will remove <strong>{loan.lender_name}</strong> ({loan.masked_account_reference}) with an outstanding balance of <strong>${loan.outstanding_balance.toLocaleString()}</strong> from your portfolio.
            </p>
            <p className="mt-1 font-medium text-rose-900">
              This action cannot be undone.
            </p>
          </div>
        </div>

        <div className="flex justify-end gap-3 pt-2">
          <Button variant="outline" onClick={onClose} disabled={loading}>
            Cancel
          </Button>
          <Button variant="danger" onClick={onConfirm} loading={loading}>
            Permanently Delete
          </Button>
        </div>
      </div>
    </Modal>
  );
};
