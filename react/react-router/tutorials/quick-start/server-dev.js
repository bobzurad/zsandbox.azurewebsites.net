import { createRequestHandler } from "@react-router/express";
import express from "express";

const app = express();

const viteDevServer = await import("vite").then((vite) =>
  vite.createServer({
    server: { middlewareMode: true },
  }),
);

app.use(viteDevServer.middlewares);

app.use(
  createRequestHandler({
    build: () =>
      viteDevServer.ssrLoadModule("virtual:react-router/server-build"),
  }),
);

app.listen(3000, () => {
  console.log(`Server is running on http://localhost:3000`);
});
