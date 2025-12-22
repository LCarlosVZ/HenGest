import React, { useEffect, useState } from "react";
import api from "../services/api"; // Importar la instancia configurada

function Veterinarios() {
  const [veterinarios, setVeterinarios] = useState([]);
  const [nuevo, setNuevo] = useState({
    nombre: "",
    cedula: "",
    telefono: "",
    correo: "",
    especialidad: "",
    estado: "activo",
  });

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    // Verificar si hay token
    const token = localStorage.getItem("token");
    if (!token) {
      window.location.href = "/login";
      return;
    }

    obtenerVeterinarios();
  }, []);

  const obtenerVeterinarios = async () => {
    try {
      setLoading(true);
      setError("");
      const res = await api.get("/veterinarios"); // Usar api
      setVeterinarios(res.data);
    } catch (err) {
      console.error("Error obteniendo veterinarios:", err);
      setError("Error al cargar veterinarios");

      // Redirigir si es error 401
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        localStorage.removeItem("admin");
        window.location.href = "/login";
      }
    } finally {
      setLoading(false);
    }
  };

  const crearVeterinario = async (e) => {
    e.preventDefault();

    // Validar campos requeridos
    if (!nuevo.nombre || !nuevo.cedula || !nuevo.telefono || !nuevo.correo) {
      alert("Por favor complete los campos requeridos (Nombre, Cédula, Teléfono, Correo)");
      return;
    }

    try {
      await api.post("/veterinarios", nuevo); // Usar api
      setNuevo({
        nombre: "",
        cedula: "",
        telefono: "",
        correo: "",
        especialidad: "",
        estado: "activo",
      });
      obtenerVeterinarios();
      alert("Veterinario creado exitosamente");
    } catch (err) {
      console.error("Error creando veterinario:", err);
      alert("Error al crear veterinario");
    }
  };

  const eliminarVeterinario = async (id) => {
    if (!window.confirm("¿Está seguro de eliminar este veterinario?")) {
      return;
    }

    try {
      await api.delete(`/veterinarios/${id}`); // Usar api
      obtenerVeterinarios();
      alert("Veterinario eliminado exitosamente");
    } catch (err) {
      console.error("Error eliminando veterinario:", err);
      alert("Error al eliminar veterinario");
    }
  };

  // Estilos CSS para inputs
  const inputStyle = "border p-2 rounded flex-grow min-w-[150px]";

  // Mostrar loading
  if (loading) {
    return (
      <div className="min-h-screen bg-gray-100 flex justify-center items-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-green-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando veterinarios...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-4xl font-bold text-green-700 mb-6 text-center">
        Gestión de Veterinarios – HENGEST
      </h1>

      {/* Mensaje de error */}
      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      {/* Formulario */}
      <form
        onSubmit={crearVeterinario}
        className="bg-white shadow-md rounded-lg p-4 flex flex-wrap gap-2 mb-6"
      >
        <input
          className={inputStyle}
          placeholder="Nombre *"
          value={nuevo.nombre}
          onChange={(e) => setNuevo({ ...nuevo, nombre: e.target.value })}
          required
        />
        <input
          className={inputStyle}
          placeholder="Cédula *"
          value={nuevo.cedula}
          onChange={(e) => setNuevo({ ...nuevo, cedula: e.target.value })}
          required
        />
        <input
          className={inputStyle}
          placeholder="Teléfono *"
          value={nuevo.telefono}
          onChange={(e) => setNuevo({ ...nuevo, telefono: e.target.value })}
          required
        />
        <input
          className={inputStyle}
          placeholder="Correo *"
          type="email"
          value={nuevo.correo}
          onChange={(e) => setNuevo({ ...nuevo, correo: e.target.value })}
          required
        />
        <input
          className={inputStyle}
          placeholder="Especialidad"
          value={nuevo.especialidad}
          onChange={(e) => setNuevo({ ...nuevo, especialidad: e.target.value })}
        />

        <select
          className={inputStyle}
          value={nuevo.estado}
          onChange={(e) => setNuevo({ ...nuevo, estado: e.target.value })}
        >
          <option value="activo">Activo</option>
          <option value="inactivo">Inactivo</option>
        </select>

        <button
          type="submit"
          className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
        >
          Agregar
        </button>
      </form>

      {/* Tabla */}
      <div className="bg-white shadow-lg rounded-lg overflow-hidden">
        <table className="w-full">
          <thead className="bg-green-600 text-white">
            <tr>
              <th className="p-3">ID</th>
              <th className="p-3">Nombre</th>
              <th className="p-3">Cédula</th>
              <th className="p-3">Teléfono</th>
              <th className="p-3">Correo</th>
              <th className="p-3">Especialidad</th>
              <th className="p-3">Estado</th>
              <th className="p-3">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {veterinarios.length === 0 ? (
              <tr>
                <td colSpan="8" className="p-4 text-center text-gray-500">
                  No hay veterinarios registrados
                </td>
              </tr>
            ) : (
              veterinarios.map((v) => (
                <tr key={v.id} className="border-b hover:bg-gray-50">
                  <td className="p-3">{v.id}</td>
                  <td className="p-3">{v.nombre}</td>
                  <td className="p-3">{v.cedula}</td>
                  <td className="p-3">{v.telefono}</td>
                  <td className="p-3">{v.correo}</td>
                  <td className="p-3">{v.especialidad || "-"}</td>
                  <td className="p-3">
                    <span className={`px-2 py-1 rounded text-sm ${
                      v.estado === 'activo' 
                        ? 'bg-green-100 text-green-800' 
                        : 'bg-red-100 text-red-800'
                    }`}>
                      {v.estado}
                    </span>
                  </td>
                  <td className="p-3">
                    <button
                      onClick={() => eliminarVeterinario(v.id)}
                      className="bg-red-600 text-white px-3 py-1 rounded hover:bg-red-700"
                    >
                      Eliminar
                    </button>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      <footer className="mt-8 text-center text-gray-600 text-sm">
        © 2025 <span className="font-semibold">HENGEST</span> — Desarrollado por{" "}
        <a href="#" className="text-green-600 hover:underline">
          LCarlosVZ
        </a>
      </footer>
    </div>
  );
}

export default Veterinarios;