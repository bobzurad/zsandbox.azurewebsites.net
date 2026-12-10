# React Router Tutorial: Quick Start

This folder contains a blank template made from scratch to show the basics of [React Router](https://reactrouter.com/home). 

This was created by following the [React Router Quick Start Tutorial](https://reactrouter.com/tutorials/quickstart), with minor changes to the `scripts` in [./package.json](package.json) to allow simpler commands when buildng and running the project.

## Building and Running

To build and run this project, you must have [node.js](https://nodejs.org/en) installed.

### Dev Build, Live-Reloading, and Debugging

Dev builds are run with a local Express server defined in [./server-dev.js](server-dev.js) and supports live-reloading when project files change.

Run the dev server: `npm run dev`

Run the dev server with debugging: `npm run debug`

 - The app will run at http://localhost:3000


### Production Build

Production builds are generated from react-router and served with react-router-serve, which is an Express-like server maintained by the react-router maintainers.

Generate Production Build: `npm run build`
 - The build will be generated in the `build` folder and can hosted on any web server.

Run the Production Build: `npm run serve`
 - This runs the generated production build and runs at http://localhost:3000