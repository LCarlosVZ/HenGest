import React, { useEffect, useState } from "react";
import api from "../../services/api";

function LogsActividad() {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/admin/actividad/reciente")
      .then(res => {
        if (res.data.success) setLogs(res.data.actividad);
      })
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <div className="p-6">Cargando logs...</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold text-blue-800 mb-6">Actividad Reciente</h1>
      <div className="bg-white rounded-lg shadow overflow-hidden">
        <table className="w-full">
          <thead className="bg-gray-50">
            <tr>
              <th className="p-3 text-left">Usuario</th>
              <th className="p-3 text-left">Acción</th>
              <th className="p-3 text-left">Detalle</th>
              <th className="p-3 text-left">Fecha</th>
            </tr>
          </thead>
          <tbody>
            {logs.map(log => (
              <tr key={log.id} className="border-t">
                <td className="p-3">{log.usuario}</td>
                <td className="p-3">{log.accion}</td>
                <td className="p-3">{log.detalle}</td>
                <td className="p-3">{new Date(log.fecha).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default LogsActividad;