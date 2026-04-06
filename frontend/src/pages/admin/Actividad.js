import React, { useEffect, useState } from "react";
import api from "../../services/api";
import { useNavigate } from "react-router-dom";

function Actividad() {
  const [actividades, setActividades] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    const cargarActividad = async () => {
      try {
        setLoading(true);
        const res = await api.get("/actividad");
        const data = Array.isArray(res.data) ? res.data : [];
        const ordenada = data.sort((a, b) => new Date(b.fecha) - new Date(a.fecha));
        setActividades(ordenada);
        setError(null);
      } catch (err) {
        if (err.response && err.response.status === 401) {
          localStorage.removeItem("token");
          navigate("/login");
        } else {
          setError("Error al cargar la actividad");
        }
      } finally {
        setLoading(false);
      }
    };
    cargarActividad();
  }, [navigate]);

  if (loading) return <div className="p-6 text-gray-500">Cargando actividad...</div>;
  if (error) return <div className="p-6 text-red-500">{error}</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold text-blue-800 mb-6">Actividad del Sistema</h1>
      <div className="bg-white rounded-lg shadow overflow-hidden">
        {actividades.length === 0 ? (
          <p className="p-4 text-gray-500">No hay actividad registrada</p>
        ) : (
          <table className="w-full text-left border-collapse">
            <thead className="bg-gray-100 text-gray-700">
              <tr>
                <th className="p-4 border-b">ID</th>
                <th className="p-4 border-b">Acción</th>
                <th className="p-4 border-b">Usuario</th>
                <th className="p-4 border-b">Fecha</th>
              </tr>
            </thead>
            <tbody>
              {actividades.map((item) => (
                <tr key={item.id} className="border-b hover:bg-gray-50">
                  <td className="p-4 text-gray-600">{item.id}</td>
                  <td className="p-4 font-medium text-gray-800">{item.accion}</td>
                  <td className="p-4 text-gray-600">{item.usuario}</td>
                  <td className="p-4 text-gray-500">{item.fecha}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}

export default Actividad;
