import React from 'react';
import { NavLink } from 'react-router-dom';
import {
  LayoutDashboard,
  CreditCard,
  Scale,
  FileText,
  Activity,
  History,
  UserCheck,
  LogOut,
  X,
  ShieldAlert
} from 'lucide-react';
import { useAuth } from '../../context/AuthContext';

interface SidebarProps {
  isOpen: boolean;
  onClose: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ isOpen, onClose }) => {
  const { logout } = useAuth();

  const navLinks = [
    { to: '/dashboard', label: 'Overview Dashboard', icon: LayoutDashboard },
    { to: '/loans', label: 'My Loans', icon: CreditCard },
    { to: '/advisor', label: 'Settlement Advisor', icon: Scale },
    { to: '/letters', label: 'Negotiation Letters', icon: FileText },
    { to: '/health', label: 'Financial Health', icon: Activity },
    { to: '/history', label: 'Recovery History', icon: History },
    { to: '/profile', label: 'Profile & Settings', icon: UserCheck },
  ];

  return (
    <>
      {/* Mobile backdrop */}
      {isOpen && (
        <div
          className="fixed inset-0 z-40 bg-slate-900/50 backdrop-blur-sm lg:hidden"
          onClick={onClose}
          aria-hidden="true"
        />
      )}

      {/* Sidebar container */}
      <aside
        className={`fixed inset-y-0 left-0 z-50 flex w-64 flex-col bg-slate-900 text-white transition-transform duration-300 ease-in-out lg:static lg:translate-x-0 ${
          isOpen ? 'translate-x-0' : '-translate-x-full'
        }`}
      >
        {/* Brand / Logo */}
        <div className="flex h-16 items-center justify-between px-6 border-b border-slate-800">
          <div className="flex items-center gap-2.5">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-tr from-teal-500 to-emerald-400 text-slate-950 font-black shadow-md shadow-teal-500/20">
              <Scale className="h-5 w-5 text-slate-950" />
            </div>
            <div>
              <span className="text-sm font-bold tracking-tight text-white block">DebtRelief.AI</span>
              <span className="text-[10px] text-teal-400 font-medium tracking-wide uppercase">Financial Recovery</span>
            </div>
          </div>
          <button
            onClick={onClose}
            className="rounded-lg p-1.5 text-slate-400 hover:bg-slate-800 hover:text-white lg:hidden"
            aria-label="Close Sidebar"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        {/* Navigation list */}
        <nav className="flex-1 space-y-1 px-3 py-4 overflow-y-auto">
          {navLinks.map((item) => {
            const Icon = item.icon;
            return (
              <NavLink
                key={item.to}
                to={item.to}
                onClick={() => {
                  if (window.innerWidth < 1024) onClose();
                }}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-all ${
                    isActive
                      ? 'bg-teal-500/15 text-teal-300 shadow-sm border border-teal-500/30 font-semibold'
                      : 'text-slate-300 hover:bg-slate-800/80 hover:text-white'
                  }`
                }
              >
                <Icon className="h-4 w-4 shrink-0" />
                <span>{item.label}</span>
              </NavLink>
            );
          })}
        </nav>

        {/* Hardship Notice Banner */}
        <div className="px-4 py-3 m-3 rounded-xl bg-slate-800/80 border border-slate-700/60 text-xs text-slate-300">
          <div className="flex items-center gap-1.5 font-semibold text-amber-400 mb-1">
            <ShieldAlert className="h-3.5 w-3.5" />
            <span>Borrower Rights</span>
          </div>
          <p className="text-[11px] leading-relaxed text-slate-400">
            Never pay any settlement amount without a verified, signed written agreement on official bank letterhead.
          </p>
        </div>

        {/* Bottom sign out */}
        <div className="border-t border-slate-800 p-3">
          <button
            onClick={logout}
            className="flex w-full items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium text-rose-400 hover:bg-rose-950/40 hover:text-rose-300 transition-colors"
          >
            <LogOut className="h-4 w-4" />
            <span>Sign Out</span>
          </button>
        </div>
      </aside>
    </>
  );
};
