import React from 'react';
import { Menu, LogOut, User as UserIcon, ShieldCheck, DollarSign } from 'lucide-react';
import { useAuth } from '../../context/AuthContext';
import { Link } from 'react-router-dom';

interface NavbarProps {
  onToggleSidebar: () => void;
  pageTitle: string;
}

export const Navbar: React.FC<NavbarProps> = ({ onToggleSidebar, pageTitle }) => {
  const { user, logout } = useAuth();

  return (
    <header className="sticky top-0 z-30 flex h-16 w-full items-center justify-between border-b border-slate-200 bg-white/95 px-4 backdrop-blur-md sm:px-6">
      <div className="flex items-center gap-3">
        <button
          onClick={onToggleSidebar}
          className="rounded-lg p-2 text-slate-500 hover:bg-slate-100 focus:outline-none lg:hidden"
          aria-label="Toggle Navigation Sidebar"
        >
          <Menu className="h-5 w-5" />
        </button>
        <div>
          <h1 className="text-lg font-bold text-slate-900 tracking-tight sm:text-xl">{pageTitle}</h1>
          <p className="text-xs text-slate-500 hidden sm:block">AI-Powered Debt Relief & Financial Recovery</p>
        </div>
      </div>

      <div className="flex items-center gap-3 sm:gap-4">
        {user && user.monthly_income > 0 && (
          <div className="hidden md:flex items-center gap-1.5 rounded-full bg-emerald-50 px-3 py-1 text-xs font-medium text-emerald-700 border border-emerald-200">
            <DollarSign className="h-3.5 w-3.5" />
            <span>Monthly Income: ${user.monthly_income.toLocaleString()}</span>
          </div>
        )}

        <div className="flex items-center gap-2 border-l border-slate-200 pl-3 sm:pl-4">
          <Link
            to="/profile"
            className="flex items-center gap-2 rounded-lg p-1.5 text-slate-700 hover:bg-slate-100 transition-colors"
            title="Profile & Settings"
          >
            <div className="flex h-8 w-8 items-center justify-center rounded-full bg-slate-900 text-xs font-bold text-white shadow-sm">
              {user?.full_name ? user.full_name.charAt(0).toUpperCase() : 'U'}
            </div>
            <div className="hidden text-left lg:block">
              <p className="text-xs font-semibold text-slate-900 leading-none">{user?.full_name || 'Borrower'}</p>
              <p className="text-[10px] text-slate-500 leading-tight mt-0.5">{user?.email}</p>
            </div>
          </Link>

          <button
            onClick={logout}
            className="rounded-lg p-2 text-slate-400 hover:bg-rose-50 hover:text-rose-600 transition-colors"
            title="Sign out of platform"
            aria-label="Sign out"
          >
            <LogOut className="h-4 w-4" />
          </button>
        </div>
      </div>
    </header>
  );
};
