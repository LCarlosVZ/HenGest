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
import LogsActividad from "./pages/admin/LogsActividad";
import Monitoreo from "./pages/admin/Monitoreo";
import Configuraciones from "./pages/admin/Configuraciones";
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
          path="/admin/alertas"
          element={
            <AdminLayout>
              <Alertas />
            </AdminLayout>
          }
        />

        {/* Logs de actividad */}
        <Route
          path="/admin/logs"
          element={
            <AdminLayout>
              <LogsActividad />
            </AdminLayout>
          }
        />

        {/* Monitoreo en tiempo real */}
        <Route
          path="/admin/monitoreo"
          element={
            <AdminLayout>
              <Monitoreo />
            </AdminLayout>
          }
        />

        {/* Configuraciones del sistema */}
        <Route
          path="/admin/configuraciones"
          element={
            <AdminLayout>
              <Configuraciones />
            </AdminLayout>
          }
        />

        {/* Reportes y exportación */}
        <Route
          path="/admin/reportes"
          element={
            <AdminLayout>
              <Reportes />
            </AdminLayout>
          }
        />

        {/* Ruta para reportes específicos (opcional) */}
        <Route
          path="/admin/reportes/:tipo"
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