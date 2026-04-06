import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import LocalShippingIcon from '@mui/icons-material/LocalShipping';
import PeopleIcon from '@mui/icons-material/People';
import MedicalServicesIcon from '@mui/icons-material/MedicalServices';
import DashboardIcon from '@mui/icons-material/Dashboard';
import SettingsIcon from '@mui/icons-material/Settings';
import NotificationsIcon from '@mui/icons-material/Notifications';
import AssessmentIcon from '@mui/icons-material/Assessment';
import LogoutIcon from '@mui/icons-material/Logout';
import api from "../services/api";

function Sidebar() {
  const [user, setUser] = useState(null);
  const [rol, setRol] = useState(null);
  const [alertasNoLeidas, setAlertasNoLeidas] = useState(0);
  const navigate = useNavigate();

  const decodeToken = (token) => {
    try {
      const base64Url = token.split('.')[1];
      const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
      const jsonPayload = decodeURIComponent(atob(base64).split('').map(function(c) {
          return '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2);
      }).join(''));
      return JSON.parse(jsonPayload);
    } catch (e) { return null; }
  };

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) return navigate("/login");

    // Obtener perfil y rol
    const decoded = decodeToken(token);
    if (!decoded) return navigate("/login");
    
    // El sub es un JSON stringificado
    const sub = JSON.parse(decoded.sub);
    setRol(sub.tipo);

    api.get("/perfil")
    .then(res => {
      if (res.data.usuario) setUser(res.data.usuario);
    })
    .catch(() => navigate("/login"));

    if (sub.tipo === 'admin') {
      // Obtener alertas no leídas solo para admin
      api.get("/admin/alertas?activas=true&no_leidas=true")
      .then(res => {
        if (res.data.success) {
          setAlertasNoLeidas(res.data.no_leidas || 0);
        }
      })
      .catch(err => console.log("Error obteniendo alertas:", err));
    }

  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("admin");
    navigate("/login");
  };

  const getInitials = (correo) => {
    if (!correo) return "";
    return correo.slice(0, 2).toUpperCase();
  };

  return (
    <div className="w-64 h-screen bg-gradient-to-b from-blue-800 to-blue-900 text-white fixed flex flex-col shadow-xl">

      {/* ========== HEADER - SIEMPRE VISIBLE ========== */}
      <div className="flex-shrink-0">
        <div className="border-b border-blue-700 pb-4">
          <h2 className="text-2xl font-bold p-6 flex items-center gap-2">
            HENGEST
            <span className="bg-white text-blue-800 px-2 py-1 rounded-lg text-xs">v1.0</span>
          </h2>
        </div>

        {/* Perfil de usuario */}
        {user && (
          <div className="flex items-center gap-3 px-4 py-4 bg-blue-800/50 mx-2 rounded-lg mt-2">
            <div className="w-10 h-10 bg-white text-blue-700 rounded-full flex items-center justify-center font-bold shadow-md">
              {getInitials(user.correo)}
            </div>
            <div className="flex flex-col overflow-hidden">
              <span className="text-sm font-semibold truncate">{user.correo}</span>
              <span className="text-xs text-blue-200 capitalize">{rol}</span>
            </div>
          </div>
        )}
      </div>

      {/* ========== NAVEGACIÓN - SCROLLABLE ========== */}
      <nav className="flex-1 overflow-y-auto px-3 py-4 scrollbar-thin scrollbar-thumb-blue-600 scrollbar-track-blue-900">

        {/* ========== MENÚ ADMIN ========== */}
        {rol === 'admin' && (
          <>
            <p className="text-xs text-blue-300 uppercase tracking-wider px-3 mb-1 mt-2">Principal</p>
            <Link to="/admin/dashboard" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <DashboardIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Dashboard</span>
            </Link>

            <p className="text-xs text-blue-300 uppercase tracking-wider px-3 mb-1 mt-6">Gestión</p>
            <Link to="/admin/proveedores" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <LocalShippingIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Proveedores</span>
            </Link>
            <Link to="/admin/avicultores" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <PeopleIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Avicultores</span>
            </Link>
            <Link to="/admin/veterinarios" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <MedicalServicesIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Veterinarios</span>
            </Link>

            <p className="text-xs text-blue-300 uppercase tracking-wider px-3 mb-1 mt-6">Monitoreo</p>
            <Link to="/alertas" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200 relative">
              <NotificationsIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Alertas</span>
              {alertasNoLeidas > 0 && (
                <span className="absolute right-3 bg-red-500 text-white text-xs rounded-full w-5 h-5 flex items-center justify-center">
                  {alertasNoLeidas > 9 ? '9+' : alertasNoLeidas}
                </span>
              )}
            </Link>
            <Link to="/actividad" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <AssessmentIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Actividad</span>
            </Link>
            <Link to="/monitoreo" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <DashboardIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Monitoreo</span>
            </Link>

            <p className="text-xs text-blue-300 uppercase tracking-wider px-3 mb-1 mt-6">Sistema</p>
            <Link to="/configuracion" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <SettingsIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Configuración</span>
            </Link>
            <Link to="/reportes" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <AssessmentIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Reportes</span>
            </Link>
          </>
        )}

        {/* ========== MENÚ PROVEEDOR ========== */}
        {rol === 'proveedor' && (
          <>
            <p className="text-xs text-blue-300 uppercase tracking-wider px-3 mb-1 mt-2">Panel Proveedor</p>
            <Link to="/proveedor" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <DashboardIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Dashboard</span>
            </Link>
            <Link to="/proveedor/perfil" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <PeopleIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Mis Datos</span>
            </Link>

            <p className="text-xs text-blue-300 uppercase tracking-wider px-3 mb-1 mt-6">Inventario y Ventas</p>
            <Link to="/proveedor/productos" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <LocalShippingIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Productos / Servicios</span>
            </Link>
            <Link to="/proveedor/pedidos" className="hover:bg-blue-600/80 p-3 rounded-lg flex items-center gap-3 transition-all duration-200">
              <AssessmentIcon fontSize="small" className="text-blue-200" />
              <span className="text-sm font-medium">Pedidos / Solicitudes</span>
            </Link>
          </>
        )}

        {/* Espacio adicional al final para mejor scroll */}
        <div className="h-4"></div>
      </nav>

      {/* ========== FOOTER - SIEMPRE VISIBLE ========== */}
      <div className="flex-shrink-0 px-3 pb-6 pt-2 border-t border-blue-700">
        <button
          onClick={handleLogout}
          className="w-full bg-red-600 hover:bg-red-700 p-3 rounded-lg flex items-center justify-center gap-2 transition-all duration-200 text-sm font-medium shadow-lg hover:shadow-red-500/30"
        >
          <LogoutIcon fontSize="small" />
          Cerrar sesión
        </button>
        <p className="text-center text-xs text-blue-300 mt-4">
          © 2026 HENGEST
        </p>
      </div>
    </div>
  );
}

export default Sidebar;