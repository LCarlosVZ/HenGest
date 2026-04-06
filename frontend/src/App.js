import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import Login from "./pages/Login";
import AdminLayout from "./layouts/AdminLayout";
import AdminHome from "./pages/AdminHome";

import Proveedores from "./pages/Proveedores";
import Avicultores from "./pages/Avicultores";
import Veterinarios from "./pages/Veterinarios";

// ===========================
// NUEVAS PÁGINAS ADMINISTRATIVAS
// ===========================
import Dashboard from "./pages/admin/Dashboard";
import Alertas from "./pages/admin/Alertas";
import Actividad from "./pages/admin/Actividad";
import Monitoreo from "./pages/admin/Monitoreo";
import Configuracion from "./pages/admin/Configuracion";
import Reportes from "./pages/admin/Reportes";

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
        {/* ADMIN HOME */}
        {/* =========================== */}
        <Route
          path="/admin"
          element={
            <AdminLayout>
              <AdminHome />
            </AdminLayout>
          }
        />

        {/* =========================== */}
        {/* CRUD PRINCIPAL */}
        {/* =========================== */}
        <Route
          path="/admin/proveedores"
          element={
            <AdminLayout>
              <Proveedores />
            </AdminLayout>
          }
        />

        <Route
          path="/admin/avicultores"
          element={
            <AdminLayout>
              <Avicultores />
            </AdminLayout>
          }
        />

        <Route
          path="/admin/veterinarios"
          element={
            <AdminLayout>
              <Veterinarios />
            </AdminLayout>
          }
        />

        {/* =========================== */}
        {/* NUEVAS RUTAS ADMINISTRATIVAS */}
        {/* =========================== */}

        {/* Dashboard - Estado del sistema */}
        <Route
          path="/admin/dashboard"
          element={
            <AdminLayout>
              <Dashboard />
            </AdminLayout>
          }
        />

        {/* Alertas automáticas */}
        <Route
          path="/alertas"
          element={
            <AdminLayout>
              <Alertas />
            </AdminLayout>
          }
        />

        {/* Logs de actividad */}
        <Route
          path="/actividad"
          element={
            <AdminLayout>
              <Actividad />
            </AdminLayout>
          }
        />

        {/* Monitoreo en tiempo real */}
        <Route
          path="/monitoreo"
          element={
            <AdminLayout>
              <Monitoreo />
            </AdminLayout>
          }
        />

        {/* Configuraciones del sistema */}
        <Route
          path="/configuracion"
          element={
            <AdminLayout>
              <Configuracion />
            </AdminLayout>
          }
        />

        {/* Reportes y exportación */}
        <Route
          path="/reportes"
          element={
            <AdminLayout>
              <Reportes />
            </AdminLayout>
          }
        />

        {/* Ruta para reportes específicos (opcional) */}
        <Route
          path="/reportes/:tipo"
          element={
            <AdminLayout>
              <Reportes />
            </AdminLayout>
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
                <a href="/admin" className="inline-block mt-6 bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700">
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