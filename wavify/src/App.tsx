import React, { useState } from 'react';
import { 
  Music, 
  Copy, 
  Settings, 
  Search, 
  FolderOpen, 
  Play, 
  StopCircle, 
  CheckCircle2, 
  AlertCircle, 
  RefreshCw,
  Trash2,
  Lock
} from 'lucide-react';
import { motion, AnimatePresence } from 'motion/react';

// === UI Components ===

const Card = ({ title, children, className = "" }: { title?: string, children: React.ReactNode, className?: string }) => (
  <div className={`bg-bg-surface border border-outline rounded-xl p-4 shadow-sm ${className}`}>
    {title && <h3 className="text-text-high font-bold mb-4">{title}</h3>}
    {children}
  </div>
);

const Button = ({ 
  children, 
  variant = 'primary', 
  onClick, 
  disabled = false,
  className = ""
}: { 
  children: React.ReactNode, 
  variant?: 'primary' | 'secondary' | 'error' | 'ghost',
  onClick?: () => void,
  disabled?: boolean,
  className?: string
}) => {
  const variants = {
    primary: 'bg-primary text-on-primary hover:bg-opacity-90',
    secondary: 'bg-bg-elevated text-text-high hover:bg-opacity-80',
    error: 'bg-error text-white hover:bg-opacity-90',
    ghost: 'bg-transparent text-text-medium hover:bg-primary-dim hover:text-primary'
  };

  return (
    <button 
      onClick={onClick}
      disabled={disabled}
      className={`px-4 py-2 rounded-lg font-medium transition-all flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed ${variants[variant]} ${className}`}
    >
      {children}
    </button>
  );
};

const Switch = ({ label, checked, onChange, color = 'bg-primary' }: { label: string, checked: boolean, onChange: (v: boolean) => void, color?: string }) => (
  <label className="flex items-center justify-between w-full py-2 cursor-pointer group">
    <span className="text-text-medium text-sm group-hover:text-text-high transition-colors">{label}</span>
    <div 
      onClick={() => onChange(!checked)}
      className={`w-10 h-5 rounded-full relative transition-colors ${checked ? color : 'bg-bg-elevated'}`}
    >
      <div className={`absolute top-1 left-1 w-3 h-3 bg-white rounded-full transition-transform ${checked ? 'translate-x-5' : ''}`} />
    </div>
  </label>
);

// === Pages ===

const OrganizePage = () => {
  const [isProcessing, setIsProcessing] = useState(false);
  const [progress, setProgress] = useState(0);

  return (
    <div className="flex flex-col lg:flex-row gap-6 h-full overflow-hidden">
      {/* Settings Column */}
      <div className="w-full lg:w-72 flex flex-col gap-6 shrink-0 h-full overflow-y-auto pr-2 custom-scrollbar">
        <Card title="Carpetas">
          <div className="flex flex-col gap-4">
            <div className="flex flex-col gap-1.5 text-xs text-text-medium">
              <span>Origen</span>
              <div className="flex gap-2">
                <input readOnly placeholder="C:/Musica/Origen" className="bg-bg-base border border-outline rounded p-2 flex-1 text-text-high outline-none focus:border-primary transition-colors h-9" />
                <Button variant="secondary" className="px-2 h-9"><FolderOpen size={16} /></Button>
              </div>
            </div>
            <div className="flex flex-col gap-1.5 text-xs text-text-medium">
              <span>Destino</span>
              <div className="flex gap-2">
                <input readOnly placeholder="D:/Musica/Biblioteca" className="bg-bg-base border border-outline rounded p-2 flex-1 text-text-high outline-none focus:border-primary transition-colors h-9" />
                <Button variant="secondary" className="px-2 h-9"><FolderOpen size={16} /></Button>
              </div>
            </div>
          </div>
        </Card>

        <Card title="Opciones" className="flex-1">
          <div className="flex flex-col gap-1">
            <Switch label="Buscar metadata online" checked={true} onChange={() => {}} />
            <Switch label="Descargar covers" checked={true} onChange={() => {}} />
            <Switch label="Organizar en carpetas" checked={true} onChange={() => {}} />
            <Switch label="Subcarpetas por año" checked={false} onChange={() => {}} />
            <Switch label="Convertir WAV → FLAC" checked={true} onChange={() => {}} />
            <Switch label="Mover archivos" checked={false} onChange={() => {}} color="bg-error" />
          </div>
        </Card>

        <div className="mt-auto pt-4 border-t border-outline flex flex-col gap-3">
          {!isProcessing ? (
            <Button className="w-full py-4 text-lg" onClick={() => setIsProcessing(true)}>
              <Play size={20} fill="currentColor" /> INICIAR
            </Button>
          ) : (
            <Button variant="error" className="w-full py-4 text-lg" onClick={() => setIsProcessing(false)}>
              <StopCircle size={20} /> DETENER
            </Button>
          )}
        </div>
      </div>

      {/* Log Column */}
      <div className="flex-1 flex flex-col gap-4 h-full overflow-hidden bg-bg-surface border border-outline rounded-xl p-6">
        <div className="flex items-center justify-between mb-2">
          <h2 className="text-2xl font-bold">Organizar Biblioteca</h2>
          <div className="flex gap-2">
            <div className="bg-secondary bg-opacity-20 text-secondary text-xs font-bold px-3 py-1 rounded-full border border-secondary border-opacity-30">
              Procesados: 0
            </div>
            <div className="bg-primary bg-opacity-20 text-primary text-xs font-bold px-3 py-1 rounded-full border border-primary border-opacity-30">
              Convertidos: 0
            </div>
            <div className="bg-error bg-opacity-20 text-error text-xs font-bold px-3 py-1 rounded-full border border-error border-opacity-30">
              Errores: 0
            </div>
          </div>
        </div>

        <div className="flex flex-col gap-2">
          <div className="flex justify-between text-xs text-text-medium uppercase tracking-wider">
            <span>{isProcessing ? 'Procesando: archivo_042.mp3' : 'Esperando archivos...'}</span>
            <span>{isProcessing ? '42/120' : '0%'}</span>
          </div>
          <div className="w-full h-1.5 bg-bg-elevated rounded-full overflow-hidden">
            <motion.div 
              className="h-full bg-primary" 
              initial={{ width: 0 }}
              animate={{ width: isProcessing ? '35%' : '0%' }}
              transition={{ duration: 0.5 }}
            />
          </div>
        </div>

        <div className="flex-1 bg-bg-base border border-outline rounded-lg overflow-y-auto p-4 font-mono text-sm custom-scrollbar">
          {!isProcessing ? (
            <div className="h-full flex items-center justify-center text-text-disabled italic">
              Sin actividad reciente
            </div>
          ) : (
            <div className="flex flex-col gap-2">
              {[...Array(20)].map((_, i) => (
                <div key={i} className="flex items-center gap-4 py-1.5 border-b border-outline border-opacity-30 last:border-0 group">
                  <div className={`w-2 h-2 rounded-full ${i % 7 === 0 ? 'bg-error' : i % 5 === 0 ? 'bg-primary' : 'bg-secondary'}`} />
                  <span className="text-text-medium w-16 tabular-nums">{1000 + i}</span>
                  <span className="text-text-high flex-1 truncate">song_title_{i}.flac</span>
                  <span className="text-text-disabled text-xs hidden group-hover:block transition-all">Artist - Album</span>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

const DuplicatesPage = () => {
  return (
    <div className="flex flex-col lg:flex-row gap-6 h-full overflow-hidden">
      <div className="w-full lg:w-72 shrink-0 flex flex-col gap-6">
        <Card title="Limpieza">
          <p className="text-text-medium text-xs mb-6 leading-relaxed">
            Escaneo por MD5: identifica archivos idénticos independientemente del nombre. 
            El original se identifica por la ruta más corta o fecha más antigua.
          </p>
          <div className="flex flex-col gap-1.5 text-xs text-text-medium mb-6">
            <span>Carpeta a escanear</span>
            <div className="flex gap-2">
              <input readOnly placeholder="Escoger carpeta..." className="bg-bg-base border border-outline rounded p-2 flex-1 text-text-high outline-none focus:border-primary h-9" />
              <Button variant="secondary" className="px-2 h-9"><FolderOpen size={16} /></Button>
            </div>
          </div>
          <Button className="w-full mb-3 py-3">ESCANEAR</Button>
          <Button variant="secondary" className="w-full mb-3">MARCAR AUTOMÁTICO</Button>
          <Button variant="error" className="w-full py-3"><Trash2 size={18} /> ELIMINAR</Button>
        </Card>
      </div>

      <div className="flex-1 flex flex-col gap-4 bg-bg-surface border border-outline rounded-xl p-6 h-full overflow-hidden">
        <h2 className="text-2xl font-bold mb-2">Duplicados Encontrados</h2>
        
        <div className="flex-1 overflow-y-auto custom-scrollbar pr-2">
          {[1, 2, 3].map((group) => (
            <div key={group} className="mb-6 bg-bg-base bg-opacity-40 rounded-xl border border-outline overflow-hidden">
              <div className="bg-bg-elevated px-4 py-2 flex justify-between items-center border-b border-outline">
                <span className="text-primary font-mono text-xs font-bold uppercase tracking-widest">Grupo {group} — Hash: a3f8c2e9...</span>
                <span className="text-text-medium text-xs">3 copias • 12.4 MB recuperables</span>
              </div>
              <div className="p-2 flex flex-col gap-1">
                <div className="flex items-center gap-4 p-2 rounded-lg hover:bg-bg-surface transition-colors border border-transparent">
                  <div className="w-6 h-6 flex items-center justify-center text-primary"><Lock size={14} /></div>
                  <div className="flex-1 min-w-0">
                    <div className="text-sm font-medium truncate text-text-high">queen_bohemian_rhapsody.mp3</div>
                    <div className="text-xs text-text-disabled truncate">C:/Musica/Queen/A Night at the Opera</div>
                  </div>
                  <div className="text-xs text-text-medium font-mono">4.2 MB</div>
                </div>
                {[1, 2].map((i) => (
                  <div key={i} className="flex items-center gap-4 p-2 rounded-lg hover:bg-bg-surface transition-colors group">
                    <div className="w-6 h-6 flex items-center justify-center">
                       <input type="checkbox" className="w-4 h-4 rounded border-outline bg-bg-base checked:bg-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="text-sm font-medium truncate text-text-high">copia_{i}_rhapsody.mp3</div>
                      <div className="text-xs text-text-disabled truncate">D:/Downloads/Temp/OldMusic</div>
                    </div>
                    <div className="text-xs text-text-medium font-mono">4.2 MB</div>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

const SettingsPage = () => {
  return (
    <div className="max-w-3xl mx-auto w-full flex flex-col gap-6 py-4">
      <h2 className="text-2xl font-bold mb-4">Ajustes de Wavify</h2>
      
      <Card title="Interfaz">
        <div className="flex flex-col gap-4">
          <div className="flex items-center justify-between">
            <div className="flex flex-col">
              <span className="text-text-high font-medium">Modo de apariencia</span>
              <span className="text-text-disabled text-xs">Cofigura el tema visual de la aplicación</span>
            </div>
            <select className="bg-bg-base border border-outline rounded-lg p-2 text-text-medium outline-none focus:border-primary text-sm min-w-[140px]">
              <option>Dark</option>
              <option>Light</option>
              <option>System</option>
            </select>
          </div>
        </div>
      </Card>

      <Card title="MusicBrainz API">
        <div className="flex flex-col gap-6">
          <div className="flex flex-col gap-3">
             <div className="flex justify-between items-end">
                <span className="text-text-high font-medium">Calidad de carátula</span>
                <span className="text-primary font-bold">500 px</span>
             </div>
             <input type="range" min="250" max="1200" step="250" className="w-full accent-primary bg-bg-elevated h-1 rounded-full cursor-pointer appearance-none" />
             <div className="flex justify-between text-[10px] text-text-disabled font-bold px-1">
                <span>SPEED</span>
                <span>QUALITY</span>
             </div>
          </div>
        </div>
      </Card>

      <Card title="General">
         <div className="flex items-center justify-between py-2">
            <span className="text-text-high font-medium">Idioma</span>
            <div className="bg-bg-elevated px-4 py-2 rounded-lg text-text-medium text-sm">Español</div>
         </div>
      </Card>
    </div>
  );
};

// === Main Application ===

export default function App() {
  const [activeTab, setActiveTab] = useState('organize');

  const navItems = [
    { id: 'organize', icon: Music, label: 'Organizar' },
    { id: 'duplicates', icon: Copy, label: 'Duplicados' },
    { id: 'settings', icon: Settings, label: 'Ajustes' },
  ];

  return (
    <div className="flex h-screen bg-bg-base overflow-hidden selection:bg-primary-dim selection:text-primary">
      {/* Sidebar */}
      <aside className="w-64 bg-bg-surface border-r border-outline flex flex-col shrink-0">
        <div className="p-8 flex items-center gap-3">
          <div className="bg-primary p-2 rounded-xl text-white">
            <Music size={24} strokeWidth={2.5} />
          </div>
          <h1 className="text-2xl font-black text-primary tracking-tighter">
            Wavify
          </h1>
        </div>

        <nav className="flex-1 px-4 flex flex-col gap-2 mt-4">
          {navItems.map((item) => (
            <button
              key={item.id}
              onClick={() => setActiveTab(item.id)}
              className={`flex items-center gap-4 px-4 py-3.5 rounded-xl font-medium transition-all duration-200 group ${
                activeTab === item.id 
                ? 'bg-primary-dim text-primary' 
                : 'text-text-medium hover:bg-bg-elevated hover:text-text-high'
              }`}
            >
              <item.icon size={20} />
              <span>{item.label}</span>
              {activeTab === item.id && (
                <motion.div 
                  layoutId="active-pill" 
                  className="ml-auto w-1.5 h-1.5 rounded-full bg-primary shadow-[0_0_8px_rgba(74,144,226,0.6)]" 
                />
              )}
            </button>
          ))}
        </nav>

        <div className="p-6 border-t border-outline flex flex-col gap-1">
          <span className="text-[10px] font-bold text-text-disabled tracking-[0.2em] uppercase">PatoLógico Estudio</span>
          <span className="text-xs text-text-disabled">v1.0.0 Stable</span>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 p-8 overflow-hidden flex flex-col relative">
        <AnimatePresence mode="wait">
          <motion.div
            key={activeTab}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            transition={{ duration: 0.2 }}
            className="flex-1 overflow-hidden"
          >
            {activeTab === 'organize' && <OrganizePage />}
            {activeTab === 'duplicates' && <DuplicatesPage />}
            {activeTab === 'settings' && <SettingsPage />}
          </motion.div>
        </AnimatePresence>

        {/* Global Styles for Custom Scrollbar */}
        <style dangerouslySetInnerHTML={{ __html: `
          .custom-scrollbar::-webkit-scrollbar { width: 6px; }
          .custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
          .custom-scrollbar::-webkit-scrollbar-thumb { background: #3C4043; border-radius: 10px; }
          .custom-scrollbar::-webkit-scrollbar-thumb:hover { background: #4A90E2; }
        `}} />
      </main>
    </div>
  );
}
