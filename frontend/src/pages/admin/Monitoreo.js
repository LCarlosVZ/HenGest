import React, { useEffect, useState } from "react";
import api from "../../services/api";
import { useNavigate } from "react-router-dom";

function Monitoreo() {
  const [datos, setDatos] = useState({
    proveedores: 0,
    veterinarios: 0,
    avicultores: 0
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    const cargarDatos = async () => {
      try {
        setLoading(true);
        const [resProv, resVet, resAvi] = await Promise.all([
          api.get("/proveedores"),
          api.get("/veterinarios"),
          api.get("/avicultores")
        ]);

        const totalProveedores = Array.isArray(resProv.data) ? resProv.data.length : (resProv.data.total || 0);
        const totalVeterinarios = Array.isArray(resVet.data) ? resVet.data.length : (resVet.data.total || 0);
        const totalAvicultores = Array.isArray(resAvi.data) ? resAvi.data.length : (resAvi.data.total || 0);

        setDatos({
          proveedores: totalProveedores,
          veterinarios: totalVeterinarios,
          avicultores: totalAvicultores
        });
        setError(null);
      } catch (err) {
        if (err.response && err.response.status === 401) {
          localStorage.removeItem("token");
          navigate("/login");
        } else {
          setError("Error al cargar los datos de monitoreo");
        }
      } finally {
        setLoading(false);
      }
    };
    cargarDatos();
  }, [navigate]);

  if (loading) return <div className="p-6 text-gray-500">Cargando monitoreo...</div>;
  if (error) return <div className="p-6 text-red-500">{error}</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold text-blue-800 mb-6">Monitoreo</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white p-6 rounded-lg shadow-md border-l-4 border-blue-500">
          <h2 className="text-gray-600 text-sm font-bold uppercase tracking-wider">Total Proveedores</h2>
          <p className="text-4xl font-bold text-gray-800 mt-2">{datos.proveedores}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow-md border-l-4 border-green-500">
          <h2 className="text-gray-600 text-sm font-bold uppercase tracking-wider">Total Veterinarios</h2>
          <p className="text-4xl font-bold text-gray-800 mt-2">{datos.veterinarios}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow-md border-l-4 border-yellow-500">
          <h2 className="text-gray-600 text-sm font-bold uppercase tracking-wider">Total Avicultores</h2>
          <p className="text-4xl font-bold text-gray-800 mt-2">{datos.avicultores}</p>
        </div>
      </div>
    </div>
  );
}

export default Monitoreo;