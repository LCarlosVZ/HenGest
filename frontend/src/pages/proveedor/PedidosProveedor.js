import { useEffect, useState } from "react";
import api from "../../services/api";
import AssessmentIcon from '@mui/icons-material/Assessment';
import CheckCircleOutlineIcon from '@mui/icons-material/CheckCircleOutline';
import HighlightOffIcon from '@mui/icons-material/HighlightOff';
import DateRangeIcon from '@mui/icons-material/DateRange';
import InfoIcon from '@mui/icons-material/Info';
import CheckCircleIcon from '@mui/icons-material/CheckCircle';
import ErrorIcon from '@mui/icons-material/Error';

function PedidosProveedor() {
  const [pedidos, setPedidos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [alert, setAlert] = useState(null);

  useEffect(() => {
    cargarPedidos();
  }, []);

  const cargarPedidos = () => {
    setLoading(true);
    api.get("/proveedor/pedidos")
      .then(res => {
        setPedidos(res.data);
        setLoading(false);
      })
      .catch(err => {
        console.error("Error cargando pedidos:", err);
        setLoading(false);
      });
  };

  const gestionarPedido = (id, nuevoEstado) => {
    const accion = nuevoEstado === 'aprobado' ? "¿Aprobar este pedido?" : "¿Rechazar este pedido?";
    if (window.confirm(accion)) {
      api.put(`/pedidos/${id}`, { estado: nuevoEstado })
        .then(res => {
          setAlert({ tipo: "success", mensaje: res.data.mensaje });
          cargarPedidos();
          setTimeout(() => setAlert(null), 3000);
        })
        .catch(err => {
          setAlert({ tipo: "error", mensaje: err.response?.data?.mensaje || "Error al gestionar pedido" });
          setTimeout(() => setAlert(null), 3000);
        });
    }
  };

  const getStatusBadge = (status) => {
    switch (status) {
      case 'pendiente':
        return <span className="px-3 py-1 bg-orange-100 text-orange-700 rounded-full text-xs font-bold uppercase tracking-wider">Pendiente</span>;
      case 'aprobado':
        return <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-xs font-bold uppercase tracking-wider">Aprobado</span>;
      case 'rechazado':
        return <span className="px-3 py-1 bg-red-100 text-red-700 rounded-full text-xs font-bold uppercase tracking-wider">Rechazado</span>;
      default:
        return <span className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-xs font-bold uppercase tracking-wider">{status}</span>;
    }
  };

  return (
    <div className="animate-fadeIn">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-800 flex items-center gap-3">
          <AssessmentIcon className="text-blue-600" fontSize="large" />
          Pedidos y Solicitudes
        </h1>
        <p className="text-gray-600 mt-2">Gestione los pedidos realizados por los avicultores.</p>
      </div>

      {alert && (
        <div className={`mb-6 p-4 rounded-xl flex items-center gap-3 animate-slideDown ${
          alert.tipo === "success" ? "bg-green-100 text-green-800 border border-green-200" : "bg-red-100 text-red-800 border border-red-200"
        }`}>
          {alert.tipo === "success" ? <CheckCircleIcon /> : <ErrorIcon />}
          <span className="font-medium">{alert.mensaje}</span>
        </div>
      )}

      <div className="bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden">
        <table className="w-full text-left border-collapse">
          <thead className="bg-gray-50 border-b border-gray-100">
            <tr>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider">ID / Fecha</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider">Avicultor (Cliente)</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider">Producto</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider">Cantidad</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider text-center">Estado</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider text-right">Acción</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-50">
            {loading ? (
               <tr>
                 <td colSpan="6" className="px-6 py-12 text-center text-gray-400">Cargando pedidos...</td>
               </tr>
            ) : pedidos.map((p) => (
              <tr key={p.id} className="hover:bg-blue-50/20 transition-colors group">
                <td className="px-6 py-4">
                  <div className="font-bold text-gray-800">#{p.id}</div>
                  <div className="text-xs text-gray-400 flex items-center gap-1">
                    <DateRangeIcon fontSize="inherit" />
                    {new Date(p.fecha_creacion).toLocaleDateString()}
                  </div>
                </td>
                <td className="px-6 py-4">
                  <div className="font-medium text-gray-700">{p.cliente_nombre}</div>
                  <div className="text-xs text-blue-500 font-semibold italic uppercase tracking-tighter">ID Cliente: {p.cliente_id}</div>
                </td>
                <td className="px-6 py-4">
                  <div className="font-medium text-gray-800">{p.producto_nombre}</div>
                </td>
                <td className="px-6 py-4 font-bold text-gray-700">x{p.cantidad}</td>
                <td className="px-6 py-4 text-center">
                  {getStatusBadge(p.estado)}
                </td>
                <td className="px-6 py-4 text-right">
                  {p.estado === 'pendiente' ? (
                    <div className="flex justify-end gap-3 opacity-0 group-hover:opacity-100 transition-opacity">
                      <button
                        onClick={() => gestionarPedido(p.id, 'aprobado')}
                        className="bg-green-600 hover:bg-green-700 text-white p-2 rounded-lg shadow-lg shadow-green-500/20 transition-all hover:scale-110"
                        title="Aprobar Pedido"
                      >
                        <CheckCircleOutlineIcon fontSize="small" />
                      </button>
                      <button
                        onClick={() => gestionarPedido(p.id, 'rechazado')}
                        className="bg-red-600 hover:bg-red-700 text-white p-2 rounded-lg shadow-lg shadow-red-500/20 transition-all hover:scale-110"
                        title="Rechazar Pedido"
                      >
                        <HighlightOffIcon fontSize="small" />
                      </button>
                    </div>
                  ) : (
                    <div className="text-xs text-gray-400 font-medium">Finalizado</div>
                  )}
                </td>
              </tr>
            ))}
            {pedidos.length === 0 && !loading && (
              <tr>
                <td colSpan="6" className="px-6 py-12 text-center text-gray-400">No se han recibido pedidos todavía.</td>
              </tr>
            )}
          </tbody>
        </table>
      </div>

      <div className="mt-8 p-6 bg-gray-50 rounded-2xl border border-gray-100 flex gap-4">
        <InfoIcon className="text-blue-500" />
        <p className="text-sm text-gray-600 leading-relaxed italic uppercase tracking-tight">
          <strong>Aviso:</strong> Una vez aprobado o rechazado un pedido, el estado no podrá ser revertido. Asegúrese de contar con stock disponible antes de aprobar cualquier solicitud.
        </p>
      </div>
    </div>
  );
}

export default PedidosProveedor;
