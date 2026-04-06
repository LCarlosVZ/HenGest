// src/pages/Proveedores.js
import React, { useEffect, useState } from "react";
import api from "../services/api"; // Importar la instancia configurada

function Proveedores() {
  const [proveedores, setProveedores] = useState([]);
  const [nuevo, setNuevo] = useState({
    nombre: "",
    contacto: "",
    direccion: "",
    calificacion: "",
    correo: "",
    password: "",
  });

  const [editando, setEditando] = useState(null);
  const [modalAbierto, setModalAbierto] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    // Verificar si hay token
    const token = localStorage.getItem("token");
    if (!token) {
      window.location.href = "/login";
      return;
    }

    obtenerProveedores();
  }, []);

  const obtenerProveedores = async () => {
    try {
      setLoading(true);
      setError("");
      const res = await api.get("/proveedores"); // Usar api en lugar de axios
      setProveedores(res.data);
    } catch (err) {
      console.error("Error obteniendo proveedores:", err);
      setError("Error al cargar proveedores");

      // Redirigir si es error 401 (no autorizado)
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        localStorage.removeItem("admin");
        window.location.href = "/login";
      }
    } finally {
      setLoading(false);
    }
  };

  const crearProveedor = async (e) => {
    e.preventDefault();
    if (!nuevo.nombre || !nuevo.contacto || !nuevo.direccion) {
      alert("Por favor complete los campos requeridos");
      return;
    }

    try {
      await api.post("/proveedores", nuevo); // Usar api
      setNuevo({ nombre: "", contacto: "", direccion: "", calificacion: "", correo: "", password: "" });
      obtenerProveedores();
      alert("Proveedor creado exitosamente");
    } catch (err) {
      console.error("Error creando proveedor:", err);
      alert("Error al crear proveedor");
    }
  };

  const eliminarProveedor = async (id) => {
    if (!window.confirm("¿Está seguro de eliminar este proveedor?")) {
      return;
    }

    try {
      await api.delete(`/proveedores/${id}`); // Usar api
      obtenerProveedores();
      alert("Proveedor eliminado exitosamente");
    } catch (err) {
      console.error("Error eliminando proveedor:", err);
      alert("Error al eliminar proveedor");
    }
  };

  const abrirModal = (proveedor) => {
    setEditando({...proveedor}); // Crear copia
    setModalAbierto(true);
  };

  const cerrarModal = () => {
    setEditando(null);
    setModalAbierto(false);
  };

  const guardarCambios = async (e) => {
    e.preventDefault();
    try {
      await api.put(`/proveedores/${editando.id}`, editando); // Usar api
      cerrarModal();
      obtenerProveedores();
      alert("Proveedor actualizado exitosamente");
    } catch (err) {
      console.error("Error actualizando proveedor:", err);
      alert("Error al actualizar proveedor");
    }
  };

  // Mostrar loading
  if (loading) {
    return (
      <div className="min-h-screen bg-gray-100 flex justify-center items-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando proveedores...</p>
        </div>
      </div>
    );
  }

  // Mostrar error leve si falla la carga
  const errorDisplay = error && proveedores.length === 0 ? (
    <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4 w-full max-w-5xl text-center">
      <p>{error}. Por favor, intente recargar la página o verifique su conexión.</p>
      {error.includes("401") && (
        <button
          onClick={() => window.location.href = "/login"}
          className="mt-2 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Ir al login
        </button>
      )}
    </div>
  ) : null;

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center p-6">
      <h1 className="text-4xl font-bold text-blue-700 mb-8">
        Gestión de Proveedores – HENGEST
      </h1>

      {/* Mensaje de error (si existe) */}
      {errorDisplay || (error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4 w-full max-w-5xl">
          {error}
        </div>
      ))}

      {/* Formulario */}
      <form
        onSubmit={crearProveedor}
        className="flex flex-wrap gap-2 bg-white shadow-md p-4 rounded-lg mb-6 w-full max-w-5xl"
      >
        <input
          type="text"
          placeholder="Nombre *"
          className="border p-2 rounded flex-grow min-w-[200px]"
          value={nuevo.nombre}
          onChange={(e) => setNuevo({ ...nuevo, nombre: e.target.value })}
          required
        />
        <input
          type="text"
          placeholder="Contacto *"
          className="border p-2 rounded flex-grow min-w-[200px]"
          value={nuevo.contacto}
          onChange={(e) => setNuevo({ ...nuevo, contacto: e.target.value })}
          required
        />
        <input
          type="text"
          placeholder="Dirección *"
          className="border p-2 rounded flex-grow min-w-[150px]"
          value={nuevo.direccion}
          onChange={(e) => setNuevo({ ...nuevo, direccion: e.target.value })}
          required
        />
        <input
          type="email"
          placeholder="Correo *"
          className="border p-2 rounded flex-grow min-w-[150px]"
          value={nuevo.correo}
          onChange={(e) => setNuevo({ ...nuevo, correo: e.target.value })}
          required
        />
        <input
          type="password"
          placeholder="Contraseña *"
          minLength="6"
          className="border p-2 rounded flex-grow min-w-[150px]"
          value={nuevo.password}
          onChange={(e) => setNuevo({ ...nuevo, password: e.target.value })}
          required
        />

        <select
          className="border p-2 rounded w-32"
          value={nuevo.calificacion}
          onChange={(e) => setNuevo({ ...nuevo, calificacion: e.target.value })}
        >
          <option value="">Calif.</option>
          {[1, 2, 3, 4, 5].map((n) => (
            <option key={n} value={n}>
              {n}
            </option>
          ))}
        </select>

        <button
          type="submit"
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Agregar
        </button>
      </form>

      {/* Tabla */}
      <div className="bg-white shadow-lg rounded-lg overflow-hidden w-full max-w-5xl">
        <table className="w-full border-collapse">
          <thead>
            <tr className="bg-blue-600 text-white">
              <th className="p-3">ID</th>
              <th className="p-3">Nombre</th>
              <th className="p-3">Correo</th>
              <th className="p-3">Contacto</th>
              <th className="p-3">Dirección</th>
              <th className="p-3">Calificación</th>
              <th className="p-3">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {proveedores.length === 0 ? (
              <tr>
                <td colSpan="6" className="p-4 text-center text-gray-500">
                  No hay proveedores registrados
                </td>
              </tr>
            ) : (
              proveedores.map((p) => (
                <tr key={p.id} className="border-b hover:bg-gray-50">
                  <td className="p-3">{p.id}</td>
                  <td className="p-3">{p.nombre}</td>
                  <td className="p-3">{p.correo || "N/A"}</td>
                  <td className="p-3">{p.contacto}</td>
                  <td className="p-3">{p.direccion}</td>
                  <td className="p-3">
                    {p.calificacion ? "⭐".repeat(p.calificacion) : "Sin calificar"}
                  </td>
                  <td className="p-3 flex gap-2">
                    <button
                      onClick={() => abrirModal(p)}
                      className="bg-yellow-500 text-white px-3 py-1 rounded hover:bg-yellow-600"
                    >
                      Editar
                    </button>
                    <button
                      onClick={() => eliminarProveedor(p.id)}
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

      {/* Modal */}
      {modalAbierto && (
        <div className="fixed inset-0 bg-black bg-opacity-40 flex justify-center items-center z-50">
          <div className="bg-white p-6 rounded-lg shadow-lg w-96">
            <h2 className="text-xl font-bold mb-4 text-center">
              Editar Proveedor
            </h2>

            <form onSubmit={guardarCambios} className="flex flex-col gap-3">
              <input
                type="text"
                placeholder="Nombre"
                className="border p-2 rounded"
                value={editando.nombre || ""}
                onChange={(e) =>
                  setEditando({ ...editando, nombre: e.target.value })
                }
                required
              />
              <input
                type="text"
                placeholder="Contacto"
                className="border p-2 rounded"
                value={editando.contacto || ""}
                onChange={(e) =>
                  setEditando({ ...editando, contacto: e.target.value })
                }
                required
              />
              <input
                type="text"
                placeholder="Dirección"
                className="border p-2 rounded"
                value={editando.direccion || ""}
                onChange={(e) =>
                  setEditando({ ...editando, direccion: e.target.value })
                }
                required
              />
              <input
                type="email"
                placeholder="Correo"
                className="border p-2 rounded"
                value={editando.correo || ""}
                onChange={(e) =>
                  setEditando({ ...editando, correo: e.target.value })
                }
                required
              />
              <input
                type="password"
                placeholder="Nueva Contraseña (opcional)"
                minLength="6"
                className="border p-2 rounded"
                value={editando.password || ""}
                onChange={(e) =>
                  setEditando({ ...editando, password: e.target.value })
                }
              />
              <select
                className="border p-2 rounded"
                value={editando.calificacion || ""}
                onChange={(e) =>
                  setEditando({ ...editando, calificacion: e.target.value })
                }
              >
                <option value="">Sin calificar</option>
                {[1, 2, 3, 4, 5].map((n) => (
                  <option key={n} value={n}>
                    {n}
                  </option>
                ))}
              </select>

              <div className="flex justify-between mt-3">
                <button
                  type="button"
                  onClick={cerrarModal}
                  className="bg-gray-400 text-white px-4 py-2 rounded hover:bg-gray-500"
                >
                  Cancelar
                </button>
                <button
                  type="submit"
                  className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
                >
                  Guardar
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      <footer className="mt-8 text-gray-600 text-sm">
        © 2026 <span className="font-semibold">HENGEST</span> — Desarrollado por{" "}
        <span className="text-blue-600">LCarlosVZ</span>
      </footer>
    </div>
  );
}

export default Proveedores;