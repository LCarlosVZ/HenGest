import React, { useEffect, useState } from "react";
import api from "../../services/api";
import { useNavigate } from "react-router-dom";

function Reportes() {
  const [reportes, setReportes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [mensajeGeneracion, setMensajeGeneracion] = useState(null);
  const [fechaInicio, setFechaInicio] = useState("");
  const [fechaFin, setFechaFin] = useState("");
  const navigate = useNavigate();

  const cargarReportes = async () => {
    try {
      setLoading(true);
      let query = "/reportes";
      if (fechaInicio || fechaFin) {
        const params = new URLSearchParams();
        if (fechaInicio) params.append("fecha_inicio", fechaInicio);
        if (fechaFin) params.append("fecha_fin", fechaFin);
        query += `?${params.toString()}`;
      }
      const res = await api.get(query);
      setReportes(Array.isArray(res.data) ? res.data : []);
      setError(null);
    } catch (err) {
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        navigate("/login");
      } else {
        setError("Error al cargar los reportes");
      }
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    cargarReportes();
    // eslint-disable-next-line
  }, []);

  const generarReporte = async () => {
    try {
      setMensajeGeneracion(null);
      setError(null);
      const res = await api.post("/reportes", { tipo: "general" });
      setMensajeGeneracion(res.data.mensaje || "Reporte generado correctamente");
      cargarReportes();
    } catch (err) {
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        navigate("/login");
      } else {
        setError("Error al generar el reporte");
      }
    }
  };

  const descargarReporte = async (id, nombre) => {
    try {
      setError(null);
      const res = await api.get(`/reportes/${id}/descargar`, {
        responseType: 'blob'
      });
      
      const url = window.URL.createObjectURL(new Blob([res.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `${nombre}.pdf`);
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    } catch (err) {
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        navigate("/login");
      } else {
        setError("Error al descargar el reporte");
      }
    }
  };

  const eliminarReporte = async (id) => {
    if (!window.confirm("¿Seguro que deseas eliminar este reporte?")) return;
    try {
      setError(null);
      await api.delete(`/reportes/${id}`);
      cargarReportes();
    } catch (err) {
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        navigate("/login");
      } else {
        setError("Error al eliminar el reporte");
      }
    }
  };

  if (loading) return <div className="p-6 text-gray-500">Cargando reportes...</div>;

  const aplicarFiltros = (e) => {
    e.preventDefault();
    cargarReportes();
  };

  const limpiarFiltros = () => {
    setFechaInicio("");
    setFechaFin("");
    // Se necesita forzar la carga sin params, así que lo hacemos directamente:
    setTimeout(() => {
      api.get("/reportes").then(res => {
        setReportes(Array.isArray(res.data) ? res.data : []);
      });
    }, 0);
  };

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-blue-800">Reportes</h1>
        <button 
          onClick={generarReporte}
          className="bg-green-600 hover:bg-green-700 text-white font-bold py-2 px-4 rounded shadow transition-colors"
        >
          Generar Nuevo Reporte
        </button>
      </div>

      <div className="bg-white p-4 rounded-lg shadow mb-6">
        <form onSubmit={aplicarFiltros} className="flex items-end gap-4">
          <div>
            <label className="block text-sm font-semibold text-gray-700 mb-1">Fecha Inicio</label>
            <input 
              type="date" 
              value={fechaInicio} 
              onChange={(e) => setFechaInicio(e.target.value)} 
              className="border p-2 rounded" 
            />
          </div>
          <div>
            <label className="block text-sm font-semibold text-gray-700 mb-1">Fecha Fin</label>
            <input 
              type="date" 
              value={fechaFin} 
              onChange={(e) => setFechaFin(e.target.value)} 
              className="border p-2 rounded" 
            />
          </div>
          <button type="submit" className="bg-blue-600 text-white px-4 py-2 rounded shadow hover:bg-blue-700">Filtrar</button>
          <button type="button" onClick={limpiarFiltros} className="bg-gray-400 text-white px-4 py-2 rounded shadow hover:bg-gray-500">Limpiar</button>
        </form>
      </div>

      {error && <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-md">{error}</div>}
      {mensajeGeneracion && <div className="mb-4 p-3 bg-blue-100 text-blue-700 rounded-md">{mensajeGeneracion}</div>}

      <div className="bg-white rounded-lg shadow overflow-hidden">
        {reportes.length === 0 ? (
          <p className="p-4 text-gray-500">No hay reportes disponibles</p>
        ) : (
          <table className="w-full text-left border-collapse">
            <thead className="bg-gray-100 text-gray-700">
              <tr>
                <th className="p-4 border-b">ID</th>
                <th className="p-4 border-b">Nombre</th>
                <th className="p-4 border-b">Fecha</th>
                <th className="p-4 border-b text-right">Acciones</th>
              </tr>
            </thead>
            <tbody>
              {reportes.map((reporte) => (
                <tr key={reporte.id} className="border-b hover:bg-gray-50">
                  <td className="p-4 text-gray-600">{reporte.id}</td>
                  <td className="p-4 font-medium text-gray-800">{reporte.nombre}</td>
                  <td className="p-4 text-gray-500">{reporte.fecha}</td>
                  <td className="p-4 text-right flex justify-end gap-2 text-sm">
                    <button 
                      onClick={() => descargarReporte(reporte.id, reporte.nombre)}
                      className="bg-blue-600 hover:bg-blue-700 text-white px-3 py-1 rounded shadow transition-colors"
                    >
                      Descargar
                    </button>
                    <button 
                      onClick={() => eliminarReporte(reporte.id)}
                      className="bg-red-500 hover:bg-red-600 text-white px-3 py-1 rounded shadow transition-colors"
                    >
                      Eliminar
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}

export default Reportes;