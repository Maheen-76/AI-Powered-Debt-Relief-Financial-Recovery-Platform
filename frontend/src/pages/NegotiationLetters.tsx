import React, { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { api } from '../services/api';
import { Loan, NegotiationDocument, DocumentVersion } from '../types';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import {
  FileText,
  Copy,
  Download,
  Printer,
  RotateCcw,
  Save,
  CheckSquare,
  ShieldCheck,
  CheckCircle2,
  Sparkles,
  History,
  AlertCircle
} from 'lucide-react';

export const NegotiationLetters: React.FC = () => {
  const [searchParams] = useSearchParams();
  const preselectedLoanId = searchParams.get('loanId');
  const queryLumpSum = searchParams.get('lumpSum');
  const queryOutstanding = searchParams.get('outstanding');

  const [loans, setLoans] = useState<Loan[]>([]);
  const [selectedLoanId, setSelectedLoanId] = useState<string>(preselectedLoanId || '');

  // Form State
  const [formData, setFormData] = useState({
    lender_name: 'Apex National Bank',
    loan_type: 'Personal Loan',
    account_reference: 'APX-98765432',
    outstanding_balance: queryOutstanding || '22000',
    overdue_days: '60',
    monthly_income: '4000',
    essential_expenses: '2500',
    affordable_monthly_payment: '300',
    proposed_lump_sum: queryLumpSum || '11000',
    document_type: 'Settlement request letter',
    tone: 'Formal',
    hardship_reason: 'Severe medical emergency, extended hospitalization, and resultant reduction in overtime income.',
    additional_context: 'Borrower has mobilized funds through close family support specifically for a one-time settlement.',
  });

  const [loading, setLoading] = useState(false);
  const [currentDoc, setCurrentDoc] = useState<NegotiationDocument | null>(null);
  const [editableSubject, setEditableSubject] = useState('');
  const [editableContent, setEditableContent] = useState('');
  const [copied, setCopied] = useState(false);
  const [saveLoading, setSaveLoading] = useState(false);
  const [saveSuccessMsg, setSaveSuccessMsg] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<'editor' | 'checklist' | 'history'>('editor');

  // Pre-sending checklist state
  const [checklist, setChecklist] = useState({
    verifiedAccount: false,
    verifiedAmount: false,
    confirmedAffordability: false,
    checkedWrittenTerms: false,
    verifiedOfficialAddress: false,
    insistedOnNDC: false,
  });

  // Fetch loans
  useEffect(() => {
    const fetchLoans = async () => {
      try {
        const res = await api.loans.getAll();
        setLoans(res.data);
        if (preselectedLoanId) {
          const matched = res.data.find((l) => l.id === parseInt(preselectedLoanId, 10));
          if (matched) populateFromLoan(matched);
        } else if (res.data.length > 0 && !queryOutstanding) {
          setSelectedLoanId(res.data[0].id.toString());
          populateFromLoan(res.data[0]);
        }
      } catch (err) {
        console.error('Failed to load loans:', err);
      }
    };
    fetchLoans();
  }, [preselectedLoanId]);

  const populateFromLoan = (loan: Loan) => {
    setSelectedLoanId(loan.id.toString());
    setFormData((prev) => ({
      ...prev,
      lender_name: loan.lender_name,
      loan_type: loan.loan_type,
      account_reference: loan.account_reference,
      outstanding_balance: loan.outstanding_balance.toString(),
      overdue_days: loan.overdue_days.toString(),
      affordable_monthly_payment: Math.round(loan.monthly_emi * 0.6).toString(),
      proposed_lump_sum: Math.round(loan.outstanding_balance * 0.5).toString(),
      hardship_reason: loan.notes || prev.hardship_reason,
    }));
  };

  const handleLoanSelect = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const val = e.target.value;
    setSelectedLoanId(val);
    if (val) {
      const loan = loans.find((l) => l.id === parseInt(val, 10));
      if (loan) populateFromLoan(loan);
    }
  };

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    setSaveSuccessMsg(null);
    try {
      setLoading(true);
      const payload = {
        loan_id: selectedLoanId ? parseInt(selectedLoanId, 10) : undefined,
        lender_name: formData.lender_name.trim(),
        loan_type: formData.loan_type.trim(),
        account_reference: formData.account_reference.trim(),
        outstanding_balance: parseFloat(formData.outstanding_balance) || 0,
        overdue_days: parseInt(formData.overdue_days, 10) || 0,
        monthly_income: parseFloat(formData.monthly_income) || 0,
        essential_expenses: parseFloat(formData.essential_expenses) || 0,
        affordable_monthly_payment: parseFloat(formData.affordable_monthly_payment) || 0,
        proposed_lump_sum: parseFloat(formData.proposed_lump_sum) || undefined,
        document_type: formData.document_type,
        tone: formData.tone,
        hardship_reason: formData.hardship_reason.trim(),
        additional_context: formData.additional_context.trim() || undefined,
      };

      const res = await api.negotiation.generate(payload);
      setCurrentDoc(res.data);
      setEditableSubject(res.data.subject);
      setEditableContent(res.data.content);
      setActiveTab('editor');
    } catch (err: any) {
      console.error('Generation failed:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleSaveRevision = async () => {
    if (!currentDoc) return;
    try {
      setSaveLoading(true);
      const res = await api.negotiation.update(currentDoc.id, {
        subject: editableSubject,
        content: editableContent,
        change_summary: `Manual borrower edits saved at ${new Date().toLocaleTimeString()}`,
      });
      setCurrentDoc(res.data);
      setSaveSuccessMsg(`Version ${res.data.version} saved successfully.`);
      setTimeout(() => setSaveSuccessMsg(null), 4000);
    } catch (err) {
      console.error('Save failed:', err);
    } finally {
      setSaveLoading(false);
    }
  };

  const handleRegenerate = async (toneToUse: string) => {
    if (!currentDoc) return;
    try {
      setLoading(true);
      const res = await api.negotiation.regenerate(currentDoc.id, toneToUse);
      setCurrentDoc(res.data);
      setEditableSubject(res.data.subject);
      setEditableContent(res.data.content);
      setSaveSuccessMsg(`Regenerated draft with ${toneToUse} tone.`);
      setTimeout(() => setSaveSuccessMsg(null), 4000);
    } catch (err) {
      console.error('Regenerate failed:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = () => {
    const fullText = `Subject: ${editableSubject}\n\n${editableContent}`;
    navigator.clipboard.writeText(fullText);
    setCopied(true);
    setTimeout(() => setCopied(false), 2500);
  };

  const handleDownloadTxt = () => {
    const fullText = `Subject: ${editableSubject}\n\n${editableContent}`;
    const blob = new Blob([fullText], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `Negotiation_Letter_${formData.account_reference || 'Draft'}.txt`;
    link.click();
    URL.revokeObjectURL(url);
  };

  const handlePrint = () => {
    window.print();
  };

  const allChecklistItemsChecked = Object.values(checklist).every(Boolean);

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="no-print">
        <div className="flex items-center gap-2 text-teal-700 text-xs font-bold tracking-wide uppercase mb-1">
          <FileText className="h-4 w-4" />
          <span>Scenario 2: Intelligent Negotiation Engine</span>
        </div>
        <h2 className="text-xl sm:text-2xl font-bold tracking-tight text-slate-900">
          Lender Negotiation Letter Generator
        </h2>
        <p className="text-xs text-slate-500 mt-0.5">
          Generate professional, lender-compliant hardship letters, settlement requests, and restructuring proposals using Gemini AI.
        </p>
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 no-print">
        {/* Left Form (5 cols) */}
        <div className="lg:col-span-5">
          <Card title="Negotiation Parameters" subtitle="Specify recipient lender details and communication tone">
            <form onSubmit={handleGenerate} className="space-y-3.5">
              {/* Loan Selector */}
              {loans.length > 0 && (
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Select Target Loan Account
                  </label>
                  <select
                    value={selectedLoanId}
                    onChange={handleLoanSelect}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs bg-slate-50 focus:border-teal-500 focus:outline-none focus:bg-white"
                  >
                    <option value="">Custom Debt Account</option>
                    {loans.map((l) => (
                      <option key={l.id} value={l.id}>
                        {l.lender_name} ({l.masked_account_reference}) - ${l.outstanding_balance.toLocaleString()}
                      </option>
                    ))}
                  </select>
                </div>
              )}

              {/* Document Type (8 types) */}
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">
                  Requested Document Type *
                </label>
                <select
                  value={formData.document_type}
                  onChange={(e) => setFormData({ ...formData, document_type: e.target.value })}
                  className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs font-semibold text-slate-800 bg-white focus:border-teal-500 focus:outline-none"
                >
                  <option value="Settlement request letter">1. Settlement Request Letter (Lump Sum Offer)</option>
                  <option value="EMI reduction request">2. EMI Reduction Request</option>
                  <option value="Request for revised repayment schedule">3. Request for Revised Repayment Schedule</option>
                  <option value="Temporary financial hardship request">4. Temporary Hardship Request (Moratorium)</option>
                  <option value="Request for additional time to repay">5. Request for Additional Time to Repay</option>
                  <option value="Request for a written settlement proposal">6. Request for Official Written Settlement Terms</option>
                  <option value="Request for an account statement and outstanding balance breakdown">7. Request for Itemized Account Breakdown</option>
                  <option value="Request to discuss available hardship arrangements">8. Request to Discuss Hardship Programs</option>
                </select>
              </div>

              {/* Tone (4 tones) */}
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">
                  Communication Tone *
                </label>
                <div className="grid grid-cols-4 gap-1.5">
                  {['Formal', 'Polite', 'Concise', 'Empathetic'].map((t) => (
                    <button
                      key={t}
                      type="button"
                      onClick={() => setFormData({ ...formData, tone: t })}
                      className={`rounded-lg py-1.5 text-xs font-semibold border transition-all ${
                        formData.tone === t
                          ? 'border-teal-600 bg-teal-50 text-teal-800 shadow-xs'
                          : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50'
                      }`}
                    >
                      {t}
                    </button>
                  ))}
                </div>
              </div>

              {/* Lender Name & Ref */}
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">Lender Name *</label>
                  <input
                    type="text"
                    required
                    value={formData.lender_name}
                    onChange={(e) => setFormData({ ...formData, lender_name: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">Account Ref *</label>
                  <input
                    type="text"
                    required
                    value={formData.account_reference}
                    onChange={(e) => setFormData({ ...formData, account_reference: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
              </div>

              {/* Balances */}
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">Outstanding ($) *</label>
                  <input
                    type="number"
                    step="0.01"
                    required
                    value={formData.outstanding_balance}
                    onChange={(e) => setFormData({ ...formData, outstanding_balance: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">Days Overdue</label>
                  <input
                    type="number"
                    min="0"
                    value={formData.overdue_days}
                    onChange={(e) => setFormData({ ...formData, overdue_days: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
              </div>

              {/* Offer Amounts */}
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Proposed Lump Sum ($)
                  </label>
                  <input
                    type="number"
                    step="0.01"
                    value={formData.proposed_lump_sum}
                    onChange={(e) => setFormData({ ...formData, proposed_lump_sum: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Sustainable Monthly ($)
                  </label>
                  <input
                    type="number"
                    step="0.01"
                    value={formData.affordable_monthly_payment}
                    onChange={(e) => setFormData({ ...formData, affordable_monthly_payment: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
              </div>

              {/* Hardship Reason */}
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">
                  Reason for Hardship *
                </label>
                <textarea
                  rows={2}
                  required
                  value={formData.hardship_reason}
                  onChange={(e) => setFormData({ ...formData, hardship_reason: e.target.value })}
                  className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                />
              </div>

              <Button type="submit" loading={loading} className="w-full mt-2" size="md">
                Generate Formal Negotiation Draft
              </Button>
            </form>
          </Card>
        </div>

        {/* Right Preview & Editor (7 cols) */}
        <div className="lg:col-span-7 space-y-4">
          {saveSuccessMsg && (
            <div className="rounded-xl bg-emerald-50 p-3 text-xs text-emerald-800 border border-emerald-200 flex items-center gap-2">
              <CheckCircle2 className="h-4 w-4 text-emerald-600" />
              <span>{saveSuccessMsg}</span>
            </div>
          )}

          {currentDoc ? (
            <Card className="p-0 overflow-hidden">
              {/* Tab Bar */}
              <div className="flex items-center justify-between border-b border-slate-200 bg-slate-50/90 px-4 py-2.5">
                <div className="flex items-center gap-2">
                  <button
                    onClick={() => setActiveTab('editor')}
                    className={`rounded-lg px-3 py-1.5 text-xs font-bold transition-all ${
                      activeTab === 'editor'
                        ? 'bg-white text-slate-900 shadow-xs border border-slate-200'
                        : 'text-slate-500 hover:text-slate-800'
                    }`}
                  >
                    Draft Editor (v{currentDoc.version})
                  </button>
                  <button
                    onClick={() => setActiveTab('checklist')}
                    className={`rounded-lg px-3 py-1.5 text-xs font-bold transition-all flex items-center gap-1.5 ${
                      activeTab === 'checklist'
                        ? 'bg-white text-slate-900 shadow-xs border border-slate-200'
                        : 'text-slate-500 hover:text-slate-800'
                    }`}
                  >
                    <CheckSquare className="h-3.5 w-3.5 text-teal-600" />
                    <span>Sending Checklist</span>
                    {!allChecklistItemsChecked && (
                      <span className="h-2 w-2 rounded-full bg-amber-500" />
                    )}
                  </button>
                  {currentDoc.versions && currentDoc.versions.length > 0 && (
                    <button
                      onClick={() => setActiveTab('history')}
                      className={`rounded-lg px-3 py-1.5 text-xs font-bold transition-all flex items-center gap-1.5 ${
                        activeTab === 'history'
                          ? 'bg-white text-slate-900 shadow-xs border border-slate-200'
                          : 'text-slate-500 hover:text-slate-800'
                      }`}
                    >
                      <History className="h-3.5 w-3.5" />
                      <span>Revisions ({currentDoc.versions.length})</span>
                    </button>
                  )}
                </div>

                {/* Quick actions */}
                <div className="flex items-center gap-1.5">
                  <button
                    onClick={handleCopy}
                    className="rounded-lg p-1.5 text-slate-600 hover:bg-slate-200/70 transition-colors"
                    title="Copy full text"
                  >
                    <Copy className="h-4 w-4" />
                  </button>
                  <button
                    onClick={handleDownloadTxt}
                    className="rounded-lg p-1.5 text-slate-600 hover:bg-slate-200/70 transition-colors"
                    title="Download as TXT"
                  >
                    <Download className="h-4 w-4" />
                  </button>
                  <button
                    onClick={handlePrint}
                    className="rounded-lg p-1.5 text-slate-600 hover:bg-slate-200/70 transition-colors"
                    title="Print / Save as PDF"
                  >
                    <Printer className="h-4 w-4" />
                  </button>
                </div>
              </div>

              {/* Tab 1: Editor */}
              {activeTab === 'editor' && (
                <div className="p-5 space-y-4">
                  {copied && (
                    <div className="rounded-lg bg-teal-50 p-2 text-center text-xs text-teal-800 font-semibold border border-teal-200">
                      Letter copied to clipboard!
                    </div>
                  )}

                  <div>
                    <label className="block text-[11px] font-bold text-slate-500 uppercase tracking-wider mb-1">
                      Subject Line
                    </label>
                    <input
                      type="text"
                      value={editableSubject}
                      onChange={(e) => setEditableSubject(e.target.value)}
                      className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs font-bold text-slate-900 focus:border-teal-500 focus:outline-none"
                    />
                  </div>

                  <div>
                    <label className="block text-[11px] font-bold text-slate-500 uppercase tracking-wider mb-1">
                      Letter Body
                    </label>
                    <textarea
                      rows={14}
                      value={editableContent}
                      onChange={(e) => setEditableContent(e.target.value)}
                      className="w-full rounded-lg border border-slate-300 p-3 text-xs text-slate-800 font-mono leading-relaxed focus:border-teal-500 focus:outline-none bg-slate-50/30"
                    />
                  </div>

                  <div className="flex flex-wrap items-center justify-between gap-3 pt-2 border-t border-slate-100">
                    <div className="flex items-center gap-1.5">
                      <span className="text-[11px] text-slate-500 font-semibold">Switch Tone:</span>
                      {['Formal', 'Polite', 'Concise', 'Empathetic'].map((t) => (
                        <button
                          key={t}
                          onClick={() => handleRegenerate(t)}
                          disabled={loading}
                          className="rounded-md border border-slate-200 px-2 py-0.5 text-[10px] font-semibold text-slate-600 hover:bg-slate-100 disabled:opacity-50"
                        >
                          {t}
                        </button>
                      ))}
                    </div>

                    <Button
                      onClick={handleSaveRevision}
                      loading={saveLoading}
                      size="sm"
                      variant="primary"
                      icon={<Save className="h-3.5 w-3.5" />}
                    >
                      Save Version {currentDoc.version + 1}
                    </Button>
                  </div>
                </div>
              )}

              {/* Tab 2: Sending Checklist */}
              {activeTab === 'checklist' && (
                <div className="p-5 space-y-4">
                  <div className="rounded-xl bg-amber-50 p-3.5 text-xs text-amber-900 border border-amber-200">
                    <p className="font-bold mb-1 flex items-center gap-1.5">
                      <ShieldCheck className="h-4 w-4 text-amber-600" />
                      <span>Pre-Sending Compliance & Safety Checklist</span>
                    </p>
                    <p className="text-[11px] text-amber-800">
                      Before mailing or submitting this negotiation request, confirm each protective measure below:
                    </p>
                  </div>

                  <div className="space-y-3">
                    {[
                      {
                        key: 'verifiedAccount',
                        label: 'Verify Account & Reference Details',
                        desc: 'Confirm the loan number, account reference, and recipient institution name match your latest statement.',
                      },
                      {
                        key: 'verifiedAmount',
                        label: 'Audit the Proposed Offer Figure',
                        desc: 'Ensure the proposed lump sum or reduced EMI fits strictly within your calculated surplus.',
                      },
                      {
                        key: 'confirmedAffordability',
                        label: 'Preserve Essential Living Cushion',
                        desc: 'Verify that this payment will not leave you unable to pay rent, medical care, or food.',
                      },
                      {
                        key: 'checkedWrittenTerms',
                        label: 'Insist on Written Agreement Before Disbursing',
                        desc: 'Never transmit payment over the phone based on verbal representative promises.',
                      },
                      {
                        key: 'verifiedOfficialAddress',
                        label: 'Confirm Official Grievance / Hardship Desk Address',
                        desc: 'Dispatch communication via registered mail or verified institutional email address.',
                      },
                      {
                        key: 'insistedOnNDC',
                        label: 'Mandate No Dues Certificate (NDC) & Credit Bureau Update',
                        desc: 'Ensure the agreement explicitly requires account closure and reporting within 45 days.',
                      },
                    ].map((item) => (
                      <label
                        key={item.key}
                        className="flex items-start gap-3 rounded-xl border border-slate-200 p-3 hover:bg-slate-50 cursor-pointer transition-colors"
                      >
                        <input
                          type="checkbox"
                          checked={(checklist as any)[item.key]}
                          onChange={(e) =>
                            setChecklist({ ...checklist, [item.key]: e.target.checked })
                          }
                          className="mt-0.5 h-4 w-4 rounded text-teal-600 focus:ring-teal-500"
                        />
                        <div className="text-xs">
                          <span className="font-bold text-slate-900 block">{item.label}</span>
                          <span className="text-[11px] text-slate-500">{item.desc}</span>
                        </div>
                      </label>
                    ))}
                  </div>

                  <div className="rounded-xl bg-slate-50 p-3 border border-slate-200 text-xs text-slate-600 flex items-center justify-between">
                    <span>
                      Checklist Status:{' '}
                      <strong className={allChecklistItemsChecked ? 'text-emerald-700' : 'text-amber-700'}>
                        {Object.values(checklist).filter(Boolean).length} of 6 Completed
                      </strong>
                    </span>
                    <Button
                      size="sm"
                      variant={allChecklistItemsChecked ? 'primary' : 'outline'}
                      onClick={handlePrint}
                      icon={<Printer className="h-3.5 w-3.5" />}
                    >
                      Print Formatted Letter
                    </Button>
                  </div>
                </div>
              )}

              {/* Tab 3: Revisions History */}
              {activeTab === 'history' && (
                <div className="p-5 space-y-3">
                  <h4 className="text-xs font-bold text-slate-900 uppercase">Version History</h4>
                  <div className="divide-y divide-slate-100">
                    {currentDoc.versions?.map((ver: DocumentVersion) => (
                      <div key={ver.id} className="py-3 flex items-start justify-between gap-4">
                        <div>
                          <div className="flex items-center gap-2">
                            <span className="font-bold text-xs text-slate-900">
                              Version {ver.version_number}
                            </span>
                            <span className="text-[10px] text-slate-400">
                              {ver.created_at ? new Date(ver.created_at).toLocaleString() : ''}
                            </span>
                          </div>
                          <p className="text-[11px] text-slate-600 mt-0.5">{ver.change_summary || 'Draft revision'}</p>
                        </div>
                        <Button
                          size="sm"
                          variant="ghost"
                          onClick={() => {
                            setEditableSubject(ver.subject);
                            setEditableContent(ver.content);
                            setActiveTab('editor');
                          }}
                        >
                          Load This Version
                        </Button>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </Card>
          ) : (
            <div className="rounded-2xl border-2 border-dashed border-slate-200 bg-slate-50/60 p-12 text-center">
              <FileText className="h-10 w-10 text-slate-400 mx-auto mb-3" />
              <h3 className="text-base font-bold text-slate-800">No Letter Draft Generated</h3>
              <p className="text-xs text-slate-500 max-w-md mx-auto mt-1 leading-relaxed">
                Select your document type and communication tone on the left, then click "Generate Formal Negotiation Draft".
              </p>
            </div>
          )}
        </div>
      </div>

      {/* Printable Letter View (Activated during browser print) */}
      {currentDoc && (
        <div className="hidden print:block printable-letter p-8 text-black bg-white">
          <h2 className="text-xl font-bold border-b border-black pb-2 mb-4">
            {editableSubject}
          </h2>
          <div className="text-sm font-serif whitespace-pre-wrap leading-relaxed">
            {editableContent}
          </div>
        </div>
      )}
    </div>
  );
};
