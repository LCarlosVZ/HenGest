import { useEffect, useState } from "react";
import api from "../../services/api";
import DashboardIcon from '@mui/icons-material/Dashboard';
import LocalShippingIcon from '@mui/icons-material/LocalShipping';
import AssessmentIcon from '@mui/icons-material/Assessment';
import PendingActionsIcon from '@mui/icons-material/PendingActions';

function DashboardProveedor() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/proveedor/dashboard")
      .then(res => {
        setStats(res.data);
        setLoading(false);
      })
      .catch(err => {
        console.error("Error cargando dashboard:", err);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  return (
    <div className="animate-fadeIn">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-800 flex items-center gap-3">
          <DashboardIcon className="text-blue-600" fontSize="large" />
          Panel de Control - Proveedor
        </h1>
        <p className="text-gray-600 mt-2">Bienvenido de nuevo. Aquí tienes un resumen de tu actividad.</p>
      </div>

      {stats && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          {/* Card: Total Productos */}
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow">
            <div className="flex items-center gap-4">
              <div className="p-3 bg-blue-100 rounded-xl text-blue-600">
                <LocalShippingIcon />
              </div>
              <div>
                <p className="text-sm text-gray-500 font-medium uppercase tracking-wider">Productos / Servicios</p>
                <p className="text-2xl font-bold text-gray-800">{stats.productos_count}</p>
              </div>
            </div>
          </div>

          {/* Card: Pedidos Totales */}
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow">
            <div className="flex items-center gap-4">
              <div className="p-3 bg-purple-100 rounded-xl text-purple-600">
                <AssessmentIcon />
              </div>
              <div>
                <p className="text-sm text-gray-500 font-medium uppercase tracking-wider">Pedidos Recibidos</p>
                <p className="text-2xl font-bold text-gray-800">{stats.pedidos_count}</p>
              </div>
            </div>
          </div>

          {/* Card: Pedidos Pendientes */}
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow">
            <div className="flex items-center gap-4">
              <div className="p-3 bg-orange-100 rounded-xl text-orange-600">
                <PendingActionsIcon />
              </div>
              <div>
                <p className="text-sm text-gray-500 font-medium uppercase tracking-wider">Pendientes de Aprobación</p>
                <p className="text-2xl font-bold text-orange-600">{stats.pedidos_pendientes}</p>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Sección Informativa o Gráfica Simbolica */}
      <div className="bg-gradient-to-r from-blue-600 to-indigo-700 p-8 rounded-2xl text-white shadow-lg">
        <h2 className="text-xl font-bold mb-2">Consejo para Proveedores</h2>
        <p className="text-blue-100 max-w-2xl leading-relaxed">
          Mantén tus productos actualizados y responde rápidamente a los pedidos pendientes para mejorar tu calificación promedio en el sistema HENGEST.
        </p>
        <button className="mt-4 bg-white text-blue-700 px-6 py-2 rounded-lg font-semibold hover:bg-blue-50 transition-colors">
          Ver mis productos
        </button>
      </div>
    </div>
  );
}

export default DashboardProveedor;
