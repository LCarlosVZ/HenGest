import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import Login from "./pages/Login";
import AdminLayout from "./layouts/AdminLayout";
import AdminHome from "./pages/AdminHome";

import Proveedores from "./pages/Proveedores";
import Avicultores from "./pages/Avicultores";
import Veterinarios from "./pages/Veterinarios";

function App() {
  return (
    <Router>
      <Routes>

        {/* RUTAS PÚBLICAS */}
        <Route path="/" element={<Home />} />
        <Route path="/login" element={<Login />} />

        {/* ADMIN HOME */}
        <Route
          path="/admin"
          element={
            <AdminLayout>
              <AdminHome />
            </AdminLayout>
          }
        />

        {/* RUTAS ADMIN */}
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

        {/* 404 */}
        <Route
          path="*"
          element={<h2 className="p-6">Página no encontrada</h2>}
        />
      </Routes>
    </Router>
  );
}

export default App;

