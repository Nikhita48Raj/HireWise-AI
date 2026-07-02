import { Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import Predict from "./pages/Predict";
import Results from "./pages/Results";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/predict" element={<Predict />} />
      <Route path="/results" element={<Results />} />
    </Routes>
  );
}

export default App;