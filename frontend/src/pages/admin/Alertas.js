import React, { useEffect, useState } from "react";
import api from "../../services/api";
import { useNavigate } from "react-router-dom";

function Alertas() {
  const [alertas, setAlertas] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  const cargarAlertas = async () => {
    try {
      setLoading(true);
      const res = await api.get("/alertas");
      setAlertas(res.data || []);
      setError(null);
    } catch (err) {
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        navigate("/login");
      } else {
        setError("Error al cargar las alertas");
      }
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    cargarAlertas();
    // eslint-disable-next-line
  }, []);

  const marcarLeida = async (id) => {
    try {
      await api.put(`/alertas/${id}`);
      cargarAlertas();
    } catch (err) {
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        navigate("/login");
      } else {
        console.error("Error al marcar alerta", err);
      }
    }
  };

  if (loading) return <div className="p-6 text-gray-500">Cargando alertas...</div>;
  if (error) return <div className="p-6 text-red-500">{error}</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold text-blue-800 mb-6">Alertas</h1>
      <div className="bg-white rounded-lg shadow overflow-hidden">
        {alertas.length === 0 ? (
          <p className="p-4 text-gray-500">No hay alertas</p>
        ) : (
          alertas.map((alerta) => (
            <div key={alerta.id} className="border-b p-4 flex justify-between items-center">
              <div>
                <span className={`px-2 py-1 rounded text-xs font-semibold ${
                  alerta.tipo === 'error' ? 'bg-red-100 text-red-800' :
                  alerta.tipo === 'warning' ? 'bg-yellow-100 text-yellow-800' :
                  'bg-blue-100 text-blue-800'
                }`}>
                  {alerta.tipo ? alerta.tipo.toUpperCase() : 'INFO'}
                </span>
                <p className="font-semibold text-gray-800 mt-2">{alerta.mensaje}</p>
                <p className="text-sm text-gray-500">{alerta.fecha}</p>
              </div>
              <div>
                {!alerta.leida && (
                  <button 
                    onClick={() => marcarLeida(alerta.id)} 
                    className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded shadow transition-colors"
                  >
                    Marcar como leída
                  </button>
                )}
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default Alertas;