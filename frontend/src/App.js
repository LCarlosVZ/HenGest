import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import Login from "./pages/Login";
import AdminLayout from "./layouts/AdminLayout";
import AdminHome from "./pages/AdminHome";
import ProtectedRoute from "./components/ProtectedRoute";

import Proveedores from "./pages/Proveedores";
import Avicultores from "./pages/Avicultores";
import Veterinarios from "./pages/Veterinarios";

// ===========================
// PÁGINAS ADMINISTRATIVAS
// ===========================
import Dashboard from "./pages/admin/Dashboard";
import Alertas from "./pages/admin/Alertas";
import Actividad from "./pages/admin/Actividad";
import Monitoreo from "./pages/admin/Monitoreo";
import Configuracion from "./pages/admin/Configuracion";
import Reportes from "./pages/admin/Reportes";

// ===========================
// PÁGINAS PROVEEDOR
// ===========================
import DashboardProveedor from "./pages/proveedor/DashboardProveedor";
import PerfilProveedor from "./pages/proveedor/PerfilProveedor";
import ProductosProveedor from "./pages/proveedor/ProductosProveedor";
import PedidosProveedor from "./pages/proveedor/PedidosProveedor";

function App() {
  return (
    <Router>
      <Routes>

        {/* =========================== */}
        {/* RUTAS PÚBLICAS */}
        {/* =========================== */}
        <Route path="/" element={<Home />} />
        <Route path="/login" element={<Login />} />

        {/* =========================== */}
        {/* RUTAS ADMINISTRADOR (PROTEGIDAS) */}
        {/* =========================== */}
        <Route
          path="/admin"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><AdminHome /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin/dashboard"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Dashboard /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin/proveedores"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Proveedores /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin/avicultores"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Avicultores /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin/veterinarios"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Veterinarios /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/alertas"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Alertas /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/actividad"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Actividad /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/monitoreo"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Monitoreo /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/configuracion"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Configuracion /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/reportes"
          element={
            <ProtectedRoute role="admin">
              <AdminLayout><Reportes /></AdminLayout>
            </ProtectedRoute>
          }
        />

        {/* =========================== */}
        {/* RUTAS PROVEEDOR (PROTEGIDAS) */}
        {/* =========================== */}
        <Route
          path="/proveedor"
          element={
            <ProtectedRoute role="proveedor">
              <AdminLayout><DashboardProveedor /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/proveedor/perfil"
          element={
            <ProtectedRoute role="proveedor">
              <AdminLayout><PerfilProveedor /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/proveedor/productos"
          element={
            <ProtectedRoute role="proveedor">
              <AdminLayout><ProductosProveedor /></AdminLayout>
            </ProtectedRoute>
          }
        />

        <Route
          path="/proveedor/pedidos"
          element={
            <ProtectedRoute role="proveedor">
              <AdminLayout><PedidosProveedor /></AdminLayout>
            </ProtectedRoute>
          }
        />

        {/* =========================== */}
        {/* 404 - Página no encontrada */}
        {/* =========================== */}
        <Route
          path="*"
          element={
            <div className="min-h-screen bg-gray-100 flex items-center justify-center">
              <div className="text-center">
                <h1 className="text-6xl font-bold text-blue-600">404</h1>
                <p className="text-xl text-gray-600 mt-4">Página no encontrada</p>
                <a href="/" className="inline-block mt-6 bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700">
                  Volver al inicio
                </a>
              </div>
            </div>
          }
        />
      </Routes>
    </Router>
  );
}

export default App;