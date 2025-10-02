/// <reference path="../pb_data/types.d.ts" />
migrate((app) => {
  const collection = new Collection({
    "createRule": null,
    "deleteRule": null,
    "fields": [
      {
        "autogeneratePattern": "[a-z0-9]{15}",
        "hidden": false,
        "id": "text3208210256",
        "max": 15,
        "min": 15,
        "name": "id",
        "pattern": "^[a-z0-9]+$",
        "presentable": false,
        "primaryKey": true,
        "required": true,
        "system": true,
        "type": "text"
      },
      {
        "cascadeDelete": false,
        "collectionId": "pbc_3011010242",
        "hidden": false,
        "id": "relation643686883",
        "maxSelect": 1,
        "minSelect": 0,
        "name": "estado",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "relation"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor3965141129",
        "maxSize": 0,
        "name": "geografia",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor3931107515",
        "maxSize": 0,
        "name": "infraestructura",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor890727787",
        "maxSize": 0,
        "name": "economia",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor1751987113",
        "maxSize": 0,
        "name": "capital_humano",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor503921669",
        "maxSize": 0,
        "name": "seguridad",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor4262745709",
        "maxSize": 0,
        "name": "crecimiento",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor4291823154",
        "maxSize": 0,
        "name": "oportunidades",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor874313833",
        "maxSize": 0,
        "name": "ambiental",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor2709445870",
        "maxSize": 0,
        "name": "sectores_clave",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor492313077",
        "maxSize": 0,
        "name": "conclusion",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "convertURLs": false,
        "hidden": false,
        "id": "editor1943162055",
        "maxSize": 0,
        "name": "inteligencia_competitiva",
        "presentable": false,
        "required": false,
        "system": false,
        "type": "editor"
      },
      {
        "hidden": false,
        "id": "autodate2990389176",
        "name": "created",
        "onCreate": true,
        "onUpdate": false,
        "presentable": false,
        "system": false,
        "type": "autodate"
      },
      {
        "hidden": false,
        "id": "autodate3332085495",
        "name": "updated",
        "onCreate": true,
        "onUpdate": true,
        "presentable": false,
        "system": false,
        "type": "autodate"
      }
    ],
    "id": "pbc_3147908853",
    "indexes": [],
    "listRule": null,
    "name": "estados_info",
    "system": false,
    "type": "base",
    "updateRule": null,
    "viewRule": null
  });

  return app.save(collection);
}, (app) => {
  const collection = app.findCollectionByNameOrId("pbc_3147908853");

  return app.delete(collection);
})
