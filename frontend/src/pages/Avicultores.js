import React, { useEffect, useState } from "react";
import api from "../services/api"; // Importar la instancia configurada

function Avicultores() {
  const [avicultores, setAvicultores] = useState([]);
  const [nuevo, setNuevo] = useState({
    nombre: "",
    cedula: "",
    telefono: "",
    correo: "",
    password: "",
    lote_asignado: "",
    estado: "activo",
    experiencia: "",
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

    obtenerAvicultores();
  }, []);

  const obtenerAvicultores = async () => {
    try {
      setLoading(true);
      setError("");
      const res = await api.get("/avicultores"); // Usar api
      setAvicultores(res.data);
    } catch (err) {
      console.error("Error obteniendo avicultores:", err);
      setError("Error al cargar avicultores");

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

  const crearAvicultor = async (e) => {
    e.preventDefault();

    // Validar campos requeridos
    if (!nuevo.nombre || !nuevo.cedula || !nuevo.telefono || !nuevo.correo || !nuevo.lote_asignado) {
      alert("Por favor complete los campos requeridos (Nombre, Cédula, Teléfono, Correo, Lote)");
      return;
    }

    try {
      await api.post("/avicultores", nuevo); // Usar api
      setNuevo({
        nombre: "",
        cedula: "",
        telefono: "",
        correo: "",
        password: "",
        lote_asignado: "",
        estado: "activo",
        experiencia: "",
      });
      obtenerAvicultores();
      alert("Avicultor creado exitosamente");
    } catch (err) {
      console.error("Error creando avicultor:", err);
      alert("Error al crear avicultor");
    }
  };

  const eliminarAvicultor = async (id) => {
    if (!window.confirm("¿Está seguro de eliminar este avicultor?")) {
      return;
    }

    try {
      await api.delete(`/avicultores/${id}`); // Usar api
      obtenerAvicultores();
      alert("Avicultor eliminado exitosamente");
    } catch (err) {
      console.error("Error eliminando avicultor:", err);
      alert("Error al eliminar avicultor");
    }
  };

  const abrirModal = (avicultor) => {
    setEditando({...avicultor}); // Crear copia
    setModalAbierto(true);
  };

  const cerrarModal = () => {
    setEditando(null);
    setModalAbierto(false);
  };

  const guardarCambios = async (e) => {
    e.preventDefault();
    try {
      await api.put(`/avicultores/${editando.id}`, editando); // Usar api
      cerrarModal();
      obtenerAvicultores();
      alert("Avicultor actualizado exitosamente");
    } catch (err) {
      console.error("Error actualizando avicultor:", err);
      alert("Error al actualizar avicultor");
    }
  };

  // Mostrar loading
  if (loading) {
    return (
      <div className="min-h-screen bg-gray-100 flex justify-center items-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando avicultores...</p>
        </div>
      </div>
    );
  }
  // Mostrar error leve si falla la carga
  const errorDisplay = error && avicultores.length === 0 ? (
    <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4 w-full max-w-6xl text-center">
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
        Gestión de Avicultores – HENGEST
      </h1>

      {/* Mensaje de error (si existe) */}
      {errorDisplay || (error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4 w-full max-w-6xl">
          {error}
        </div>
      ))}

      {/* Formulario */}
      <form
        onSubmit={crearAvicultor}
        className="flex flex-wrap gap-2 bg-white shadow-md p-4 rounded-lg mb-6 max-w-6xl w-full"
      >
        <input
          type="text"
          placeholder="Nombre *"
          className="border p-2 rounded flex-grow min-w-[150px]"
          value={nuevo.nombre}
          onChange={(e) => setNuevo({ ...nuevo, nombre: e.target.value })}
          required
        />
        <input
          type="text"
          placeholder="Cédula *"
          className="border p-2 rounded flex-grow min-w-[150px]"
          value={nuevo.cedula}
          onChange={(e) => setNuevo({ ...nuevo, cedula: e.target.value })}
          required
        />
        <input
          type="text"
          placeholder="Teléfono *"
          className="border p-2 rounded flex-grow min-w-[150px]"
          value={nuevo.telefono}
          onChange={(e) => setNuevo({ ...nuevo, telefono: e.target.value })}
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
        <input
          type="text"
          placeholder="Lote asignado *"
          className="border p-2 rounded flex-grow min-w-[150px]"
          value={nuevo.lote_asignado}
          onChange={(e) =>
            setNuevo({ ...nuevo, lote_asignado: e.target.value })
          }
          required
        />

        <select
          className="border p-2 rounded min-w-[120px]"
          value={nuevo.estado}
          onChange={(e) => setNuevo({ ...nuevo, estado: e.target.value })}
        >
          <option value="activo">Activo</option>
          <option value="inactivo">Inactivo</option>
        </select>

        <input
          type="text"
          placeholder="Experiencia"
          className="border p-2 rounded flex-grow min-w-[150px]"
          value={nuevo.experiencia}
          onChange={(e) =>
            setNuevo({ ...nuevo, experiencia: e.target.value })
          }
        />

        <button
          type="submit"
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Agregar
        </button>
      </form>

      {/* Tabla */}
      <div className="bg-white shadow-lg rounded-lg overflow-hidden w-full max-w-6xl">
        <table className="w-full border-collapse">
          <thead>
            <tr className="bg-blue-600 text-white">
              <th className="p-3">ID</th>
              <th className="p-3">Nombre</th>
              <th className="p-3">Cédula</th>
              <th className="p-3">Teléfono</th>
              <th className="p-3">Correo</th>
              <th className="p-3">Lote</th>
              <th className="p-3">Estado</th>
              <th className="p-3">Experiencia</th>
              <th className="p-3">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {avicultores.length === 0 ? (
              <tr>
                <td colSpan="9" className="p-4 text-center text-gray-500">
                  No hay avicultores registrados
                </td>
              </tr>
            ) : (
              avicultores.map((a) => (
                <tr key={a.id} className="border-b hover:bg-gray-50">
                  <td className="p-3">{a.id}</td>
                  <td className="p-3">{a.nombre}</td>
                  <td className="p-3">{a.cedula}</td>
                  <td className="p-3">{a.telefono}</td>
                  <td className="p-3">{a.correo}</td>
                  <td className="p-3">{a.lote_asignado}</td>
                  <td className="p-3">
                    <span className={`px-2 py-1 rounded text-sm ${
                      a.estado === 'activo' 
                        ? 'bg-green-100 text-green-800' 
                        : 'bg-red-100 text-red-800'
                    }`}>
                      {a.estado}
                    </span>
                  </td>
                  <td className="p-3">{a.experiencia || "-"}</td>
                  <td className="p-3 flex gap-2">
                    <button
                      onClick={() => abrirModal(a)}
                      className="bg-yellow-500 text-white px-3 py-1 rounded hover:bg-yellow-600"
                    >
                      Editar
                    </button>
                    <button
                      onClick={() => eliminarAvicultor(a.id)}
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
              Editar Avicultor
            </h2>

            <form onSubmit={guardarCambios} className="flex flex-col gap-3">
              <input
                type="text"
                className="border p-2 rounded"
                placeholder="Nombre"
                value={editando.nombre || ""}
                onChange={(e) =>
                  setEditando({ ...editando, nombre: e.target.value })
                }
                required
              />
              <input
                type="text"
                className="border p-2 rounded"
                placeholder="Cédula"
                value={editando.cedula || ""}
                onChange={(e) =>
                  setEditando({ ...editando, cedula: e.target.value })
                }
                required
              />
              <input
                type="text"
                className="border p-2 rounded"
                placeholder="Teléfono"
                value={editando.telefono || ""}
                onChange={(e) =>
                  setEditando({ ...editando, telefono: e.target.value })
                }
                required
              />
              <input
                type="email"
                className="border p-2 rounded"
                placeholder="Correo"
                value={editando.correo || ""}
                onChange={(e) =>
                  setEditando({ ...editando, correo: e.target.value })
                }
                required
              />
              <input
                type="password"
                className="border p-2 rounded"
                placeholder="Nueva Contraseña (opcional)"
                minLength="6"
                value={editando.password || ""}
                onChange={(e) =>
                  setEditando({ ...editando, password: e.target.value })
                }
              />
              <input
                type="text"
                className="border p-2 rounded"
                placeholder="Lote asignado"
                value={editando.lote_asignado || ""}
                onChange={(e) =>
                  setEditando({ ...editando, lote_asignado: e.target.value })
                }
                required
              />
              <select
                className="border p-2 rounded"
                value={editando.estado || "activo"}
                onChange={(e) =>
                  setEditando({ ...editando, estado: e.target.value })
                }
              >
                <option value="activo">Activo</option>
                <option value="inactivo">Inactivo</option>
              </select>
              <input
                type="text"
                className="border p-2 rounded"
                placeholder="Experiencia"
                value={editando.experiencia || ""}
                onChange={(e) =>
                  setEditando({ ...editando, experiencia: e.target.value })
                }
              />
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

export default Avicultores;