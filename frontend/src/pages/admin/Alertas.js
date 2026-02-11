import React, { useEffect, useState } from "react";
import api from "../../services/api";

function Alertas() {
  const [alertas, setAlertas] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    cargarAlertas();
  }, []);

  const cargarAlertas = async () => {
    try {
      const res = await api.get("/admin/alertas");
      if (res.data.success) setAlertas(res.data.alertas);
    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const marcarLeida = async (id) => {
    try {
      await api.put(`/admin/alertas/${id}/leida`);
      cargarAlertas();
    } catch (error) {
      console.error(error);
    }
  };

  const resolver = async (id) => {
    try {
      await api.put(`/admin/alertas/${id}/resolver`);
      cargarAlertas();
    } catch (error) {
      console.error(error);
    }
  };

  if (loading) return <div className="p-6">Cargando alertas...</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold text-blue-800 mb-6">Alertas del Sistema</h1>
      <div className="bg-white rounded-lg shadow overflow-hidden">
        {alertas.length === 0 ? (
          <p className="p-4 text-gray-500">No hay alertas activas</p>
        ) : (
          alertas.map(alerta => (
            <div key={alerta.id} className="border-b p-4 flex justify-between items-center">
              <div>
                <span className={`px-2 py-1 rounded text-xs ${
                  alerta.tipo === 'error' ? 'bg-red-100 text-red-800' :
                  alerta.tipo === 'advertencia' ? 'bg-yellow-100 text-yellow-800' :
                  'bg-blue-100 text-blue-800'
                }`}>
                  {alerta.tipo}
                </span>
                <p className="font-semibold mt-2">{alerta.titulo}</p>
                <p className="text-sm text-gray-600">{alerta.mensaje}</p>
              </div>
              <div className="flex gap-2">
                {!alerta.leida && (
                  <button onClick={() => marcarLeida(alerta.id)} className="bg-blue-500 text-white px-3 py-1 rounded">
                    Leída
                  </button>
                )}
                <button onClick={() => resolver(alerta.id)} className="bg-green-500 text-white px-3 py-1 rounded">
                  Resolver
                </button>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default Alertas;