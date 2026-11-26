import React, { useState, useEffect } from 'react';
import { api } from '../services/api';
import { SettlementAnalysisResponse, NegotiationDocument, RepaymentRecord } from '../types';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Modal } from '../components/common/Modal';
import {
  History,
  Scale,
  FileText,
  DollarSign,
  Trash2,
  Eye,
  Calendar,
  CheckCircle2,
  Clock,
  ExternalLink
} from 'lucide-react';

export const RecoveryHistory: React.FC = () => {
  const [filter, setFilter] = useState<'all' | 'analyses' | 'letters' | 'repayments'>('all');
  const [analyses, setAnalyses] = useState<SettlementAnalysisResponse[]>([]);
  const [letters, setLetters] = useState<NegotiationDocument[]>([]);
  const [repayments, setRepayments] = useState<RepaymentRecord[]>([]);
  const [loading, setLoading] = useState(true);

  // Selected item detail modal
  const [selectedAnalysis, setSelectedAnalysis] = useState<SettlementAnalysisResponse | null>(null);
  const [selectedLetter, setSelectedLetter] = useState<NegotiationDocument | null>(null);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [anaRes, letRes, repRes] = await Promise.all([
        api.settlement.getHistory(),
        api.negotiation.getHistory(),
        api.repayments.getAll(),
      ]);
      setAnalyses(anaRes.data);
      setLetters(letRes.data);
      setRepayments(repRes.data);
    } catch (err) {
      console.error('Failed to load history:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const handleDeleteAnalysis = async (id: number) => {
    if (!window.confirm('Delete this historical settlement analysis snapshot?')) return;
    await api.settlement.delete(id);
    await fetchData();
  };

  const handleDeleteLetter = async (id: number) => {
    if (!window.confirm('Delete this negotiation letter record?')) return;
    await api.negotiation.delete(id);
    await fetchData();
  };

  const handleDeleteRepayment = async (id: number) => {
    if (!window.confirm('Delete this recorded repayment entry?')) return;
    await api.repayments.delete(id);
    await fetchData();
  };

  if (loading) {
    return (
      <div className="flex h-96 items-center justify-center">
        <div className="h-8 w-8 animate-spin rounded-full border-4 border-teal-500 border-t-transparent" />
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <div className="flex items-center gap-2 text-teal-700 text-xs font-bold tracking-wide uppercase mb-1">
            <History className="h-4 w-4" />
            <span>Audit Trail & Persistence</span>
          </div>
          <h2 className="text-xl sm:text-2xl font-bold tracking-tight text-slate-900">
            Recovery History & Historical Snapshots
          </h2>
          <p className="text-xs text-slate-500 mt-0.5">
            Immutable log of computed settlement assessments, drafted negotiation letters, and verified debt payoffs.
          </p>
        </div>

        {/* Filter buttons */}
        <div className="flex flex-wrap gap-1 rounded-xl bg-slate-100 p-1">
          {[
            { id: 'all', label: 'All Activities' },
            { id: 'analyses', label: `Analyses (${analyses.length})` },
            { id: 'letters', label: `Letters (${letters.length})` },
            { id: 'repayments', label: `Payments (${repayments.length})` },
          ].map((item) => (
            <button
              key={item.id}
              onClick={() => setFilter(item.id as any)}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
                filter === item.id
                  ? 'bg-white text-slate-900 shadow-xs'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              {item.label}
            </button>
          ))}
        </div>
      </div>

      {/* 1. Settlement Analyses Section */}
      {(filter === 'all' || filter === 'analyses') && (
        <Card
          title="Past Settlement Analyses Snapshots"
          subtitle="Saved mathematical evaluations preserving input snapshots and scenarios"
        >
          {analyses.length === 0 ? (
            <p className="text-xs text-slate-400 py-3">No settlement analyses saved in history.</p>
          ) : (
            <div className="divide-y divide-slate-100">
              {analyses.map((a) => (
                <div key={a.id} className="py-3.5 flex items-center justify-between gap-4 text-xs">
                  <div className="flex items-start gap-3">
                    <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-teal-50 text-teal-700 shrink-0 mt-0.5">
                      <Scale className="h-4 w-4" />
                    </div>
                    <div>
                      <div className="flex items-center gap-2">
                        <span className="font-bold text-slate-900 text-sm">
                          ${a.input_snapshot.current_outstanding.toLocaleString()} Debt Assessment
                        </span>
                        <Badge
                          variant={
                            a.metrics.stress_level === 'Critical'
                              ? 'danger'
                              : a.metrics.stress_level === 'High'
                              ? 'warning'
                              : a.metrics.stress_level === 'Moderate'
                              ? 'info'
                              : 'success'
                          }
                          size="sm"
                        >
                          {a.metrics.stress_level} Stress
                        </Badge>
                      </div>
                      <p className="text-[11px] text-slate-500 mt-0.5">
                        Surplus: ${a.metrics.monthly_surplus.toLocaleString()} &bull; EMI-to-Income: {a.metrics.emi_to_income_ratio}% &bull; Saved on {a.created_at ? new Date(a.created_at).toLocaleDateString() : 'N/A'}
                      </p>
                    </div>
                  </div>

                  <div className="flex items-center gap-2">
                    <Button size="sm" variant="outline" onClick={() => setSelectedAnalysis(a)}>
                      <Eye className="h-3.5 w-3.5 mr-1" /> View Scenarios
                    </Button>
                    <button
                      onClick={() => a.id && handleDeleteAnalysis(a.id)}
                      className="p-1.5 text-slate-400 hover:text-rose-600 rounded-lg hover:bg-rose-50"
                      title="Delete record"
                    >
                      <Trash2 className="h-4 w-4" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </Card>
      )}

      {/* 2. Negotiation Letters Section */}
      {(filter === 'all' || filter === 'letters') && (
        <Card
          title="Generated Negotiation Documents"
          subtitle="Saved correspondence drafts, revisions, and tone variations"
        >
          {letters.length === 0 ? (
            <p className="text-xs text-slate-400 py-3">No negotiation letters drafted in history.</p>
          ) : (
            <div className="divide-y divide-slate-100">
              {letters.map((doc) => (
                <div key={doc.id} className="py-3.5 flex items-center justify-between gap-4 text-xs">
                  <div className="flex items-start gap-3">
                    <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-sky-50 text-sky-700 shrink-0 mt-0.5">
                      <FileText className="h-4 w-4" />
                    </div>
                    <div>
                      <div className="flex items-center gap-2">
                        <span className="font-bold text-slate-900 text-sm">{doc.subject}</span>
                        <Badge variant="neutral" size="sm">{doc.tone} Tone</Badge>
                        <span className="text-[10px] text-slate-500 font-semibold bg-slate-100 px-2 py-0.5 rounded-full">v{doc.version}</span>
                      </div>
                      <p className="text-[11px] text-slate-500 mt-0.5">
                        Document Type: {doc.document_type} &bull; Updated: {doc.updated_at ? new Date(doc.updated_at).toLocaleDateString() : 'N/A'}
                      </p>
                    </div>
                  </div>

                  <div className="flex items-center gap-2">
                    <Button size="sm" variant="outline" onClick={() => setSelectedLetter(doc)}>
                      <Eye className="h-3.5 w-3.5 mr-1" /> Open Letter
                    </Button>
                    <button
                      onClick={() => handleDeleteLetter(doc.id)}
                      className="p-1.5 text-slate-400 hover:text-rose-600 rounded-lg hover:bg-rose-50"
                      title="Delete record"
                    >
                      <Trash2 className="h-4 w-4" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </Card>
      )}

      {/* 3. Repayments Section */}
      {(filter === 'all' || filter === 'repayments') && (
        <Card
          title="Verified Payment & Settlement Events"
          subtitle="Actual transactions deducted from loan balances"
        >
          {repayments.length === 0 ? (
            <p className="text-xs text-slate-400 py-3">No payment or settlement transactions recorded.</p>
          ) : (
            <div className="divide-y divide-slate-100">
              {repayments.map((r) => (
                <div key={r.id} className="py-3.5 flex items-center justify-between gap-4 text-xs">
                  <div className="flex items-start gap-3">
                    <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-emerald-50 text-emerald-700 shrink-0 mt-0.5">
                      <CheckCircle2 className="h-4 w-4" />
                    </div>
                    <div>
                      <div className="flex items-center gap-2">
                        <span className="font-bold text-slate-900 text-sm">
                          ${r.amount_paid.toLocaleString()} Paid on {r.lender_name}
                        </span>
                        <Badge variant="success" size="sm">{r.payment_type}</Badge>
                      </div>
                      <p className="text-[11px] text-slate-500 mt-0.5">
                        Date: {r.payment_date} &bull; Balance Remaining: ${r.remaining_balance_after.toLocaleString()} {r.reference_number && `&bull; Ref: ${r.reference_number}`}
                      </p>
                    </div>
                  </div>

                  <button
                    onClick={() => handleDeleteRepayment(r.id)}
                    className="p-1.5 text-slate-400 hover:text-rose-600 rounded-lg hover:bg-rose-50"
                    title="Delete entry"
                  >
                    <Trash2 className="h-4 w-4" />
                  </button>
                </div>
              ))}
            </div>
          )}
        </Card>
      )}

      {/* Analysis Snapshot Modal */}
      {selectedAnalysis && (
        <Modal
          isOpen={!!selectedAnalysis}
          onClose={() => setSelectedAnalysis(null)}
          title="Historical Settlement Snapshot"
          description={`Preserved analysis calculated on ${selectedAnalysis.created_at ? new Date(selectedAnalysis.created_at).toLocaleString() : ''}`}
          maxWidth="xl"
        >
          <div className="space-y-4 text-xs">
            <div className="grid grid-cols-2 gap-3 sm:grid-cols-4 rounded-xl bg-slate-50 p-3">
              <div>
                <span className="text-[10px] text-slate-400 uppercase font-semibold">Debt Evaluated</span>
                <p className="text-sm font-bold text-slate-900">${selectedAnalysis.input_snapshot.current_outstanding.toLocaleString()}</p>
              </div>
              <div>
                <span className="text-[10px] text-slate-400 uppercase font-semibold">Monthly Surplus</span>
                <p className="text-sm font-bold text-slate-900">${selectedAnalysis.metrics.monthly_surplus.toLocaleString()}</p>
              </div>
              <div>
                <span className="text-[10px] text-slate-400 uppercase font-semibold">Stress Level</span>
                <p className="text-sm font-bold text-rose-600">{selectedAnalysis.metrics.stress_level}</p>
              </div>
              <div>
                <span className="text-[10px] text-slate-400 uppercase font-semibold">EMI Burden</span>
                <p className="text-sm font-bold text-amber-600">{selectedAnalysis.metrics.emi_to_income_ratio}%</p>
              </div>
            </div>

            <div>
              <h4 className="font-bold text-slate-900 mb-2">Calculated Settlement Scenarios:</h4>
              <div className="space-y-2">
                {selectedAnalysis.scenarios.map((scen) => (
                  <div key={scen.id} className="rounded-xl border border-slate-200 p-3 bg-white">
                    <div className="flex justify-between items-center mb-1">
                      <span className="font-bold text-slate-900">{scen.name}</span>
                      <span className="font-bold text-teal-700">${scen.offer_amount.toLocaleString()} ({scen.offer_percentage}%)</span>
                    </div>
                    <p className="text-[11px] text-slate-600">{scen.repayment_structure}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="rounded-xl bg-slate-900 text-white p-3.5 leading-relaxed">
              <span className="text-slate-400 font-bold block mb-1">AI Executive Summary:</span>
              <p>{selectedAnalysis.guidance.executive_summary}</p>
            </div>
          </div>
        </Modal>
      )}

      {/* Letter View Modal */}
      {selectedLetter && (
        <Modal
          isOpen={!!selectedLetter}
          onClose={() => setSelectedLetter(null)}
          title={selectedLetter.subject}
          description={`Version ${selectedLetter.version} &bull; Tone: ${selectedLetter.tone}`}
          maxWidth="xl"
        >
          <div className="space-y-4">
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 font-mono text-xs text-slate-800 whitespace-pre-wrap leading-relaxed max-h-96 overflow-y-auto">
              {selectedLetter.content}
            </div>
            <div className="flex justify-end gap-2">
              <Button
                size="sm"
                variant="outline"
                onClick={() => {
                  navigator.clipboard.writeText(`Subject: ${selectedLetter.subject}\n\n${selectedLetter.content}`);
                  alert('Letter copied to clipboard!');
                }}
              >
                Copy Text
              </Button>
              <Button size="sm" onClick={() => setSelectedLetter(null)}>
                Close
              </Button>
            </div>
          </div>
        </Modal>
      )}
    </div>
  );
};
