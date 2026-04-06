import { useEffect, useState } from "react";
import api from "../../services/api";
import LocalShippingIcon from '@mui/icons-material/LocalShipping';
import AddIcon from '@mui/icons-material/Add';
import EditIcon from '@mui/icons-material/Edit';
import DeleteIcon from '@mui/icons-material/Delete';
import CloseIcon from '@mui/icons-material/Close';
import CheckCircleIcon from '@mui/icons-material/CheckCircle';
import ErrorIcon from '@mui/icons-material/Error';

function ProductosProveedor() {
  const [productos, setProductos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [currentProducto, setCurrentProducto] = useState(null);
  const [alert, setAlert] = useState(null);

  const [form, setForm] = useState({
    nombre: "",
    descripcion: "",
    precio: "",
    activo: true
  });

  useEffect(() => {
    cargarProductos();
  }, []);

  const cargarProductos = () => {
    api.get("/proveedor/productos")
      .then(res => {
        setProductos(res.data);
        setLoading(false);
      })
      .catch(err => {
        console.error("Error cargando productos:", err);
        setLoading(false);
      });
  };

  const handleOpenModal = (producto = null) => {
    if (producto) {
      setCurrentProducto(producto);
      setForm({
        nombre: producto.nombre,
        descripcion: producto.descripcion || "",
        precio: producto.precio,
        activo: producto.activo
      });
    } else {
      setCurrentProducto(null);
      setForm({ nombre: "", descripcion: "", precio: "", activo: true });
    }
    setShowModal(true);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const endpoint = currentProducto ? `/productos/${currentProducto.id}` : "/productos";
    const method = currentProducto ? "put" : "post";

    api[method](endpoint, form)
      .then(res => {
        setAlert({ tipo: "success", mensaje: res.data.mensaje });
        setShowModal(false);
        cargarProductos();
        setTimeout(() => setAlert(null), 3000);
      })
      .catch(err => {
        setAlert({ tipo: "error", mensaje: err.response?.data?.mensaje || "Error al procesar producto" });
        setTimeout(() => setAlert(null), 3000);
      });
  };

  const handleDelete = (id) => {
    if (window.confirm("¿Está seguro de eliminar este producto? Esta acción no se puede deshacer.")) {
      api.delete(`/productos/${id}`)
        .then(res => {
          setAlert({ tipo: "success", mensaje: res.data.mensaje });
          cargarProductos();
          setTimeout(() => setAlert(null), 3000);
        })
        .catch(err => {
          setAlert({ tipo: "error", mensaje: "Error al eliminar producto" });
          setTimeout(() => setAlert(null), 3000);
        });
    }
  };

  return (
    <div className="animate-fadeIn">
      <div className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-bold text-gray-800 flex items-center gap-3">
            <LocalShippingIcon className="text-blue-600" fontSize="large" />
            Gestión de Productos / Servicios
          </h1>
          <p className="text-gray-600 mt-2">Agregue, edite o elimine los productos que ofrece en el sistema.</p>
        </div>
        <button
          onClick={() => handleOpenModal()}
          className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl font-bold flex items-center gap-2 shadow-lg shadow-blue-500/30 transition-all hover:-translate-y-1"
        >
          <AddIcon /> Nuevo Producto
        </button>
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
        <table className="w-full text-left">
          <thead className="bg-gray-50 border-b border-gray-100">
            <tr>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider">Nombre</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider">Descripción</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider">Precio</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider text-center">Estado</th>
              <th className="px-6 py-4 text-xs font-bold text-gray-500 uppercase tracking-wider text-right">Acciones</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-50">
            {productos.map((prod) => (
              <tr key={prod.id} className="hover:bg-blue-50/30 transition-colors">
                <td className="px-6 py-4">
                  <div className="font-bold text-gray-800">{prod.nombre}</div>
                  <div className="text-xs text-gray-400 font-mono">ID: {prod.id}</div>
                </td>
                <td className="px-6 py-4 text-gray-600 text-sm max-w-xs truncate">{prod.descripcion}</td>
                <td className="px-6 py-4">
                  <span className="font-bold text-blue-600">
                    ${prod.precio.toLocaleString('es-CO')}
                  </span>
                </td>
                <td className="px-6 py-4 text-center">
                  <span className={`px-3 py-1 rounded-full text-xs font-bold ${
                    prod.activo ? "bg-green-100 text-green-700" : "bg-red-100 text-red-700"
                  }`}>
                    {prod.activo ? "Activo" : "Inactivo"}
                  </span>
                </td>
                <td className="px-6 py-4 text-right">
                  <div className="flex justify-end gap-2">
                    <button onClick={() => handleOpenModal(prod)} className="p-2 text-blue-600 hover:bg-blue-100 rounded-lg transition-colors">
                      <EditIcon fontSize="small" />
                    </button>
                    <button onClick={() => handleDelete(prod.id)} className="p-2 text-red-600 hover:bg-red-100 rounded-lg transition-colors">
                      <DeleteIcon fontSize="small" />
                    </button>
                  </div>
                </td>
              </tr>
            ))}
            {productos.length === 0 && !loading && (
              <tr>
                <td colSpan="5" className="px-6 py-12 text-center text-gray-400">
                  No hay productos registrados aún. Comience agregando uno nuevo.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>

      {/* Modal - Crear/Editar */}
      {showModal && (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-2xl w-full max-w-md shadow-2xl animate-popIn">
            <div className="flex justify-between items-center p-6 border-b border-gray-100">
              <h2 className="text-xl font-bold text-gray-800">
                {currentProducto ? "Editar Producto" : "Nuevo Producto"}
              </h2>
              <button onClick={() => setShowModal(false)} className="text-gray-400 hover:text-gray-600">
                <CloseIcon />
              </button>
            </div>
            
            <form onSubmit={handleSubmit} className="p-6 space-y-4">
              <div>
                <label className="block text-sm font-bold text-gray-700 mb-1 italic uppercase tracking-tighter">Nombre del Producto</label>
                <input
                  type="text"
                  required
                  className="w-full px-4 py-3 rounded-xl border border-gray-200 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all font-medium"
                  placeholder="Ej: Bulto de Alimento"
                  value={form.nombre}
                  onChange={(e) => setForm({...form, nombre: e.target.value})}
                />
              </div>

              <div>
                <label className="block text-sm font-bold text-gray-700 mb-1 italic uppercase tracking-tighter">Descripción</label>
                <textarea
                  className="w-full px-4 py-3 rounded-xl border border-gray-200 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all"
                  rows="3"
                  placeholder="Detalles sobre el producto..."
                  value={form.descripcion}
                  onChange={(e) => setForm({...form, descripcion: e.target.value})}
                />
              </div>

              <div>
                <label className="block text-sm font-bold text-gray-700 mb-1 italic uppercase tracking-tighter">Precio ($)</label>
                <input
                  type="number"
                  required
                  className="w-full px-4 py-3 rounded-xl border border-gray-200 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all font-bold"
                  placeholder="0.00"
                  value={form.precio}
                  onChange={(e) => setForm({...form, precio: e.target.value})}
                />
              </div>

              <div className="flex items-center gap-2 pt-2">
                <input
                  type="checkbox"
                  id="activo"
                  className="w-4 h-4 text-blue-600 accent-blue-600"
                  checked={form.activo}
                  onChange={(e) => setForm({...form, activo: e.target.checked})}
                />
                <label htmlFor="activo" className="text-sm font-bold text-gray-700 uppercase tracking-tighter italic">Producto habilitado para ventas</label>
              </div>

              <div className="pt-6 flex gap-3">
                <button
                  type="button"
                  onClick={() => setShowModal(false)}
                  className="flex-1 px-6 py-3 rounded-xl font-bold bg-gray-100 text-gray-700 hover:bg-gray-200 transition-all"
                >
                  Cancelar
                </button>
                <button
                  type="submit"
                  className="flex-1 px-6 py-3 rounded-xl font-bold bg-gradient-to-r from-blue-600 to-indigo-700 text-white hover:opacity-90 shadow-lg shadow-blue-500/20 transition-all"
                >
                  {currentProducto ? "Guardar Cambios" : "Crear Producto"}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

export default ProductosProveedor;
