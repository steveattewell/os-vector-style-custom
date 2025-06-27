style_template_ngd_base = """{
  "version" : 8,
  "sprite" : "https://api.os.uk/maps/vector/ngd/ota/v1/collections/ngd-base/styles/3857/sprites/sprite",
  "glyphs" : "https://api.os.uk/maps/vector/ngd/ota/v1/collections/ngd-base/styles/3857/fonts/{fontstack}/{range}.pbf",
  "sources" : {
    "ngd-base" : {
      "type" : "vector",
      "attribution" : "Contains Ordnance Survey data © Crown copyright. Use of this data is subject to terms and conditions.",
      "minzoom" : 6,
      "maxzoom" : 19,
      "scheme" : "xyz",
      "url" : "https://api.os.uk/maps/vector/ngd/ota/v1/collections/ngd-base/tiles/3857"
    }
  },
  "layers" : [ {
    "id" : "background",
    "type" : "background",
    "paint" : {
      "background-color" : "#FEFFFF"
    },
    "layout" : { }
  }, {
    "id" : "Background",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Background",
    "layout" : { },
    "paint" : {
      "fill-color" : "#A9DDEF"
    }
  }, {
    "id" : "European_land/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "European_land",
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FAFAF3"
    }
  }, {
    "id" : "OS/Zoomstack/GB_land/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "GB_land",
    "layout" : { },
    "paint" : {
      "fill-color" : "#F5F5F0"
    }
  }, {
    "id" : "OS/Zoomstack/National_parks/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "National_parks",
    "minzoom" : 5.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE",
      "fill-opacity" : 0.5
    }
  }, {
    "id" : "OS/Zoomstack/Urban_areas/National/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Urban_areas",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 5.6889,
    "maxzoom" : 9.6889,
    "layout" : { },
    "paint" : {
      "fill-color" : "rgba(220,215,198,0.3)"
    }
  }, {
    "id" : "OS/Zoomstack/Urban_areas/Regional/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Urban_areas",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 9.6889,
    "maxzoom" : 10.6889,
    "layout" : { },
    "paint" : {
      "fill-color" : "rgba(220,215,198,0.7)"
    }
  }, {
    "id" : "OS/Zoomstack/Functional_sites/Air Transport/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Functional_sites",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E6E6E6",
      "fill-opacity" : 0.5
    }
  }, {
    "id" : "OS/Zoomstack/Functional_sites/Education/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Functional_sites",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F7EACA",
      "fill-opacity" : 0.5
    }
  }, {
    "id" : "OS/Zoomstack/Functional_sites/Medical Care/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Functional_sites",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F3D8E7",
      "fill-opacity" : 0.5
    }
  }, {
    "id" : "OS/Zoomstack/Functional_sites/Road Transport/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Functional_sites",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F7F3CA",
      "fill-opacity" : 0.5
    }
  }, {
    "id" : "OS/Zoomstack/Functional_sites/Water Transport/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Functional_sites",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#D8E6F3",
      "fill-opacity" : 0.5
    }
  }, {
    "id" : "OS/Zoomstack/Greenspace:2/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Greenspace:2",
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E3F0DB"
    }
  }, {
    "id" : "OS/Zoomstack/Greenspace:2/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Greenspace:2",
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#DBE6D5",
      "line-width" : {
        "stops" : [ [ 10.4488, 0 ], [ 11.4488, 0 ], [ 12.4488, 0 ], [ 13.4488, 0 ], [ 14.4488, 0.133333 ], [ 15.4488, 0.133333 ], [ 16.4488, 0.266667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Woodland:3/Local/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Woodland:3",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#D1E7C3"
    }
  }, {
    "id" : "OS/Zoomstack/Woodland:3/National/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Woodland:3",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 5.6889,
    "maxzoom" : 10.6889,
    "layout" : { },
    "paint" : {
      "fill-color" : "rgba(209,231,195,0.6)"
    }
  }, {
    "id" : "OS/Zoomstack/Woodland:3/Regional/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Woodland:3",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 10.6889,
    "maxzoom" : 12.6889,
    "layout" : { },
    "paint" : {
      "fill-color" : "#D1E7C3"
    }
  }, {
    "id" : "OS/Zoomstack/District_buildings/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "District_buildings",
    "minzoom" : 10.6889,
    "maxzoom" : 12.6889,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6"
    }
  }, {
    "id" : "OS/Zoomstack/Local_buildings/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Local_buildings",
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6"
    }
  }, {
    "id" : "OS/Zoomstack/Contours/Index",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Contours",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 7.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#857660",
      "line-width" : {
        "stops" : [ [ 7.6889, 0.133333 ], [ 8.6889, 0.133333 ], [ 9.6889, 0.4 ], [ 10.6889, 0.4 ], [ 11.6889, 0.533333 ], [ 12.6889, 0.666667 ], [ 13.6889, 0.8 ], [ 14.6889, 0.933333 ], [ 16, 0.933333 ], [ 16.6889, 1.06667 ] ]
      },
      "line-opacity" : 0.3
    }
  }, {
    "id" : "OS/Zoomstack/Contours/Normal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Contours",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 11.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#857660",
      "line-width" : {
        "stops" : [ [ 12.6889, 0.4 ], [ 13.6889, 0.4 ], [ 14.6889, 0.533333 ], [ 16, 0.533333 ], [ 16.6889, 0.666667 ] ]
      },
      "line-opacity" : 0.3
    }
  }, {
    "id" : "OS/Zoomstack/Surfacewater/Local",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Surfacewater",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 11.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#A9DDEF",
      "fill-outline-color" : "#A9DDEF"
    }
  }, {
    "id" : "OS/Zoomstack/Surfacewater/National/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Surfacewater",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 6.6889,
    "maxzoom" : 7.6889,
    "layout" : { },
    "paint" : {
      "fill-color" : "#A9DDEF"
    }
  }, {
    "id" : "OS/Zoomstack/Surfacewater/Regional/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Surfacewater",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 7.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "fill-color" : "#A9DDEF"
    }
  }, {
    "id" : "OS/Zoomstack/Foreshore/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Foreshore",
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAD2"
    }
  }, {
    "id" : "OS/Zoomstack/Ornament/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "Ornament",
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "fill-color" : "#BABABA"
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/District",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB",
      "line-width" : 0.933333
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/Local",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 11.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB"
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/Local_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 11.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB"
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/MHW",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB",
      "line-width" : 1.6
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/MHW_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 8.6889,
    "maxzoom" : 12.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB",
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/MLW",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 10.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB",
      "line-width" : 0.8
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/MLW_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 8.6889,
    "maxzoom" : 10.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB",
      "line-width" : 0.533333
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/National",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 5.6889,
    "maxzoom" : 6.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB",
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/Regional",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 7.6889,
    "maxzoom" : 9.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB",
      "line-width" : 1.06667
    }
  }, {
    "id" : "OS/Zoomstack/Waterlines/Regional_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Waterlines",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 6.6889,
    "maxzoom" : 7.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A4DAEB",
      "line-width" : 0.533333
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Tunnels,<Null>",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "line-color" : "#949197",
      "line-dasharray" : [ 4.16667, 2.5 ],
      "line-width" : {
        "stops" : [ [ 9.4488, 0.666667 ], [ 12.4488, 0.8 ], [ 14.4488, 1.6 ], [ 16.4488, 1.6 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/A Road,0_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 7.6889,
    "maxzoom" : 8.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,0/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 7.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4E94A3",
      "line-width" : {
        "stops" : [ [ 6.4488, 4 ], [ 7.4488, 4 ], [ 8.4488, 4.66667 ], [ 9.4488, 5.33333 ], [ 10.4488, 5.66667 ], [ 12.4488, 6 ], [ 13.4488, 6.66667 ], [ 14.4488, 7.33333 ], [ 15.4488, 10.6667 ], [ 16.4488, 16 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,0_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 5.8866,
    "maxzoom" : 7.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#08B7E7",
      "line-width" : 2
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,0/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#73A06F",
      "line-width" : {
        "stops" : [ [ 5.8866, 4 ], [ 8.4488, 3.33333 ], [ 9.4488, 4 ], [ 10.4488, 5.33333 ], [ 12.4488, 5.33333 ], [ 13.4488, 6.33333 ], [ 14.4488, 7.33333 ], [ 15.4488, 10.6667 ], [ 16.4488, 16 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,0_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 5.8866,
    "maxzoom" : 8.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#77C776",
      "line-width" : {
        "stops" : [ [ 5.8866, 1.33333 ], [ 7.4488, 2 ], [ 8.4488, 1.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/A Road,0/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#A09C92",
      "line-width" : {
        "stops" : [ [ 5.8866, 2.66667 ], [ 8.4488, 2.66667 ], [ 9.4488, 3.33333 ], [ 10.4488, 4 ], [ 12.4488, 4.66667 ], [ 13.4488, 5.66667 ], [ 14.4488, 6.33333 ], [ 15.4488, 8 ], [ 16.4488, 13.3333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/B Road,0/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#9F9C93",
      "line-width" : {
        "stops" : [ [ 8.4488, 4 ], [ 9.4488, 2.66667 ], [ 10.4488, 3.33333 ], [ 12.4488, 4.66667 ], [ 13.4488, 5.66667 ], [ 14.4488, 6 ], [ 15.4488, 8 ], [ 16.4488, 13.3333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Minor,0/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 10.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#C6C6C1",
      "line-width" : {
        "stops" : [ [ 9.4488, 3 ], [ 10.4488, 3 ], [ 12.4488, 4 ], [ 13.4488, 5.33333 ], [ 14.4488, 6.66667 ], [ 15.4488, 7.33333 ], [ 16.4488, 10.6667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Local,0/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#CECDCA",
      "line-width" : {
        "stops" : [ [ 13.4488, 3.66667 ], [ 14.4488, 4.66667 ], [ 15.4488, 6 ], [ 16.4488, 8.66667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Restricted,0/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#CECDCA",
      "line-width" : {
        "stops" : [ [ 13.4488, 3.66667 ], [ 14.4488, 4.66667 ], [ 15.4488, 5.33333 ], [ 16.4488, 7.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Guided Busway,0/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#C6C6C1",
      "line-width" : {
        "stops" : [ [ 12.4488, 4 ], [ 13.4488, 4 ], [ 14.4488, 5.33333 ], [ 15.4488, 6.66667 ], [ 16.4488, 7.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/A Road,0/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 5.8866, 1.86667 ], [ 8.4488, 1.86667 ], [ 9.4488, 2.33333 ], [ 10.4488, 2.8 ], [ 12.4488, 3.26667 ], [ 13.4488, 3.96667 ], [ 14.4488, 4.43333 ], [ 15.4488, 5.6 ], [ 16.4488, 9.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/B Road,0/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 8.4488, 2.8 ], [ 9.4488, 1.86667 ], [ 10.4488, 2.33333 ], [ 12.4488, 3.26667 ], [ 13.4488, 3.96667 ], [ 14.4488, 4.2 ], [ 15.4488, 5.6 ], [ 16.4488, 9.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Minor,0/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 10.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 9.4488, 1.875 ], [ 10.4488, 1.875 ], [ 12.4488, 2.5 ], [ 13.4488, 3.33333 ], [ 14.4488, 4.16667 ], [ 15.4488, 4.58333 ], [ 16.4488, 6.66667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Local,0/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 13.4488, 2.29167 ], [ 14.4488, 2.91667 ], [ 15.4488, 3.75 ], [ 16.4488, 5.41667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Restricted,0/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 13.4488, 2.09524 ], [ 14.4488, 2.66667 ], [ 15.4488, 3.04762 ], [ 16.4488, 4.19048 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Guided Busway,0/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 12.4488, 2 ], [ 13.4488, 2 ], [ 14.4488, 2.66667 ], [ 15.4488, 3.33333 ], [ 16.4488, 3.66667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,0/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 7.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#08B7E7",
      "line-width" : {
        "stops" : [ [ 6.4488, 3 ], [ 7.4488, 3 ], [ 8.4488, 3.5 ], [ 9.4488, 4 ], [ 10.4488, 4.25 ], [ 12.4488, 4.5 ], [ 13.4488, 5 ], [ 14.4488, 5.5 ], [ 15.4488, 8 ], [ 16.4488, 12 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,0/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#77C776",
      "line-width" : {
        "stops" : [ [ 5.8866, 2.5 ], [ 8.4488, 2.08333 ], [ 9.4488, 2.5 ], [ 10.4488, 3.33333 ], [ 12.4488, 3.33333 ], [ 13.4488, 3.95833 ], [ 14.4488, 4.58333 ], [ 15.4488, 6.66667 ], [ 16.4488, 10 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,1/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 7.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4E94A3",
      "line-width" : {
        "stops" : [ [ 6.4488, 4 ], [ 7.4488, 4 ], [ 8.4488, 4.66667 ], [ 9.4488, 5.33333 ], [ 10.4488, 5.66667 ], [ 12.4488, 6 ], [ 13.4488, 6.66667 ], [ 14.4488, 7.33333 ], [ 15.4488, 10.6667 ], [ 16.4488, 16 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,1_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 5.8866,
    "maxzoom" : 7.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#08B7E7",
      "line-width" : 2
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,1/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#73A06F",
      "line-width" : {
        "stops" : [ [ 5.8866, 4 ], [ 8.4488, 3.33333 ], [ 9.4488, 4 ], [ 10.4488, 5.33333 ], [ 12.4488, 5.33333 ], [ 13.4488, 6.33333 ], [ 14.4488, 7.33333 ], [ 15.4488, 10.6667 ], [ 16.4488, 16 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,1_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 5.8866,
    "maxzoom" : 8.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#77C776",
      "line-width" : {
        "stops" : [ [ 5.8866, 1.33333 ], [ 7.4488, 2 ], [ 8.4488, 1.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/A Road,1/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#9F9C93",
      "line-width" : {
        "stops" : [ [ 5.8866, 2.66667 ], [ 8.4488, 2.66667 ], [ 9.4488, 3.33333 ], [ 10.4488, 4 ], [ 12.4488, 4.66667 ], [ 13.4488, 5.66667 ], [ 14.4488, 6.33333 ], [ 15.4488, 8 ], [ 16.4488, 13.3333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/A Road,1_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 7.6889,
    "maxzoom" : 8.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/Zoomstack/Roads/B Road,1/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#9F9C93",
      "line-width" : {
        "stops" : [ [ 8.4488, 4 ], [ 9.4488, 2.66667 ], [ 10.4488, 3.33333 ], [ 12.4488, 4.66667 ], [ 13.4488, 5.66667 ], [ 14.4488, 6 ], [ 15.4488, 8 ], [ 16.4488, 13.3333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Minor,1/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 10.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#C6C6C1",
      "line-width" : {
        "stops" : [ [ 9.4488, 3 ], [ 10.4488, 3 ], [ 12.4488, 4 ], [ 13.4488, 5.33333 ], [ 14.4488, 6.66667 ], [ 15.4488, 7.33333 ], [ 16.4488, 10.6667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Local,1/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#CECDCA",
      "line-width" : {
        "stops" : [ [ 13.4488, 3.66667 ], [ 14.4488, 4.66667 ], [ 15.4488, 6 ], [ 16.4488, 8.66667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Restricted,1/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#CECDCA",
      "line-width" : {
        "stops" : [ [ 13.4488, 3.66667 ], [ 14.4488, 4.66667 ], [ 15.4488, 5.33333 ], [ 16.4488, 7.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Guided Busway,1/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#C6C6C1",
      "line-width" : {
        "stops" : [ [ 12.4488, 4 ], [ 13.4488, 4 ], [ 14.4488, 5.33333 ], [ 15.4488, 6.66667 ], [ 16.4488, 7.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/A Road,1/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 5.8866, 1.86667 ], [ 8.4488, 1.86667 ], [ 9.4488, 2.33333 ], [ 10.4488, 2.8 ], [ 12.4488, 3.26667 ], [ 13.4488, 3.96667 ], [ 14.4488, 4.43333 ], [ 15.4488, 5.6 ], [ 16.4488, 9.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/B Road,1/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 8.4488, 2.8 ], [ 9.4488, 1.86667 ], [ 10.4488, 2.33333 ], [ 12.4488, 3.26667 ], [ 13.4488, 3.96667 ], [ 14.4488, 4.2 ], [ 15.4488, 5.6 ], [ 16.4488, 9.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Minor,1/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 10.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 9.4488, 1.875 ], [ 10.4488, 1.875 ], [ 12.4488, 2.5 ], [ 13.4488, 3.33333 ], [ 14.4488, 4.16667 ], [ 15.4488, 4.58333 ], [ 16.4488, 6.66667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Local,1/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 13.4488, 2.29167 ], [ 14.4488, 2.91667 ], [ 15.4488, 3.75 ], [ 16.4488, 5.41667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Restricted,1/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 13.4488, 2.09524 ], [ 14.4488, 2.66667 ], [ 15.4488, 3.04762 ], [ 16.4488, 4.19048 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Guided Busway,1/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 12.4488, 2 ], [ 13.4488, 2 ], [ 14.4488, 2.66667 ], [ 15.4488, 3.33333 ], [ 16.4488, 3.66667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,1/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 7.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#08B7E7",
      "line-width" : {
        "stops" : [ [ 6.4488, 3 ], [ 7.4488, 3 ], [ 8.4488, 3.5 ], [ 9.4488, 4 ], [ 10.4488, 4.25 ], [ 12.4488, 4.5 ], [ 13.4488, 5 ], [ 14.4488, 5.5 ], [ 15.4488, 8 ], [ 16.4488, 12 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,1/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#77C776",
      "line-width" : {
        "stops" : [ [ 5.8866, 2.5 ], [ 8.4488, 2.08333 ], [ 9.4488, 2.5 ], [ 10.4488, 3.33333 ], [ 12.4488, 3.33333 ], [ 13.4488, 3.95833 ], [ 14.4488, 4.58333 ], [ 15.4488, 6.66667 ], [ 16.4488, 10 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,2/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 7.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4E94A3",
      "line-width" : {
        "stops" : [ [ 6.4488, 4 ], [ 7.4488, 4 ], [ 8.4488, 4.66667 ], [ 9.4488, 5.33333 ], [ 10.4488, 5.66667 ], [ 12.4488, 6 ], [ 13.4488, 6.66667 ], [ 14.4488, 7.33333 ], [ 15.4488, 10.6667 ], [ 16.4488, 16 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,2_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 5.8866,
    "maxzoom" : 7.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#08B7E7",
      "line-width" : 2
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,2/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#73A06F",
      "line-width" : {
        "stops" : [ [ 5.8866, 4 ], [ 8.4488, 3.33333 ], [ 9.4488, 4 ], [ 10.4488, 5.33333 ], [ 12.4488, 5.33333 ], [ 13.4488, 6.33333 ], [ 14.4488, 7.33333 ], [ 15.4488, 10.6667 ], [ 16.4488, 16 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,2_1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 5.8866,
    "maxzoom" : 8.6889,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#77C776",
      "line-width" : {
        "stops" : [ [ 5.8866, 1.33333 ], [ 7.4488, 2 ], [ 8.4488, 1.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Minor,2/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 10.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#C6C6C1",
      "line-width" : {
        "stops" : [ [ 9.4488, 3 ], [ 10.4488, 3 ], [ 12.4488, 4 ], [ 13.4488, 5.33333 ], [ 14.4488, 6.66667 ], [ 15.4488, 7.33333 ], [ 16.4488, 10.6667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Motorway,2/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 7.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#08B7E7",
      "line-width" : {
        "stops" : [ [ 6.4488, 3 ], [ 7.4488, 3 ], [ 8.4488, 3.5 ], [ 9.4488, 4 ], [ 10.4488, 4.25 ], [ 12.4488, 4.5 ], [ 13.4488, 5 ], [ 14.4488, 5.5 ], [ 15.4488, 8 ], [ 16.4488, 12 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Primary,2/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 8.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#77C776",
      "line-width" : {
        "stops" : [ [ 5.8866, 2.5 ], [ 8.4488, 2.08333 ], [ 9.4488, 2.5 ], [ 10.4488, 3.33333 ], [ 12.4488, 3.33333 ], [ 13.4488, 3.95833 ], [ 14.4488, 4.58333 ], [ 15.4488, 6.66667 ], [ 16.4488, 10 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Roads/Minor,2/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Roads",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 10.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#FFFFFF",
      "line-width" : {
        "stops" : [ [ 9.4488, 1.875 ], [ 10.4488, 1.875 ], [ 12.4488, 2.5 ], [ 13.4488, 3.33333 ], [ 14.4488, 4.16667 ], [ 15.4488, 4.58333 ], [ 16.4488, 6.66667 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Railways/Multi Track",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Railways",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949197",
      "line-width" : {
        "stops" : [ [ 10.4488, 1.46667 ], [ 11.4488, 1.46667 ], [ 12.4488, 1.46667 ], [ 13.4488, 1.46667 ], [ 14.4488, 1.46667 ], [ 15.4488, 2 ], [ 16.4488, 1.33333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Railways/Narrow Gauge",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Railways",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949197",
      "line-width" : {
        "stops" : [ [ 12.4488, 0.4 ], [ 13.4488, 0.4 ], [ 14.4488, 0.4 ], [ 15.4488, 0.533333 ], [ 16.4488, 0.533333 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Railways/Single Track",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Railways",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949197",
      "line-width" : {
        "stops" : [ [ 10.4488, 1.2 ], [ 11.4488, 1.2 ], [ 12.4488, 1.2 ], [ 13.4488, 1.2 ], [ 14.4488, 1.2 ], [ 15.4488, 1.6 ], [ 16.4488, 1.6 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/Railways/Tunnel",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "Railways",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 9.6889,
    "maxzoom" : 16,
    "layout" : { },
    "paint" : {
      "line-color" : "#949197",
      "line-dasharray" : [ 4, 2 ],
      "line-width" : {
        "stops" : [ [ 10.4488, 1.06667 ], [ 11.4488, 1.06667 ], [ 12.4488, 1.06667 ], [ 13.4488, 1.06667 ], [ 14.4488, 1.06667 ], [ 15.4488, 1.6 ], [ 16.4488, 1.6 ] ]
      }
    }
  }, {
    "id" : "OS/Zoomstack/ETL",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "ETL",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#978282",
      "line-dasharray" : [ 6, 3 ],
      "line-width" : {
        "stops" : [ [ 13.4488, 1.33333 ], [ 14.4488, 1.33333 ], [ 15.4488, 2.13333 ], [ 16.4488, 1.73333 ] ]
      },
      "line-opacity" : 0.5
    }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/Light Rapid Transit Station",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 11.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Railway_stations/Light Rapid Transit Station",
      "icon-size" : {
        "stops" : [ [ 12.4488, 0.545455 ], [ 13.4488, 0.727273 ], [ 14.4488, 0.818182 ], [ 15.4488, 0.909091 ], [ 16.4488, 1 ] ]
      },
      "icon-allow-overlap" : true
    },
    "paint" : { }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/Light Rapid Transit Station And London Underground Station",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Railway_stations/Light Rapid Transit Station And London Underground Station",
      "icon-size" : {
        "stops" : [ [ 12.4488, 0.545455 ], [ 13.4488, 0.727273 ], [ 14.4488, 0.818182 ], [ 15.4488, 0.909091 ], [ 16.4488, 1 ] ]
      },
      "icon-allow-overlap" : true
    },
    "paint" : { }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/Light Rapid Transit Station And London Underground Station_1",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Railway_stations/Light Rapid Transit Station And London Underground Station_1",
      "icon-allow-overlap" : true
    },
    "paint" : { }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/Light Rapid Transit Station And Railway Station",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 11.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Railway_stations/Light Rapid Transit Station And Railway Station",
      "icon-size" : {
        "stops" : [ [ 12.4488, 0.727273 ], [ 13.4488, 0.727273 ], [ 14.4488, 0.818182 ], [ 15.4488, 0.909091 ], [ 16.4488, 1 ] ]
      },
      "icon-allow-overlap" : true
    },
    "paint" : { }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/London Underground Station",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 11.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Railway_stations/London Underground Station",
      "icon-size" : {
        "stops" : [ [ 12.4488, 0.636364 ], [ 13.4488, 0.727273 ], [ 14.4488, 0.818182 ], [ 15.4488, 0.909091 ], [ 16.4488, 1 ] ]
      },
      "icon-allow-overlap" : true
    },
    "paint" : { }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/Railway Station",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 11.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Railway_stations/Railway Station",
      "icon-size" : {
        "stops" : [ [ 12.4488, 0.636364 ], [ 13.4488, 0.727273 ], [ 14.4488, 0.772727 ], [ 15.4488, 0.909091 ], [ 16.4488, 0.909091 ] ]
      },
      "icon-allow-overlap" : true
    },
    "paint" : { }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/Railway Station And London Underground Station",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Railway_stations/Railway Station And London Underground Station",
      "icon-size" : {
        "stops" : [ [ 12.4488, 0.636364 ], [ 13.4488, 0.818182 ], [ 14.4488, 0.818182 ], [ 15.4488, 0.909091 ], [ 16.4488, 1 ] ]
      },
      "icon-allow-overlap" : true
    },
    "paint" : { }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/Railway Station And London Underground Station_1",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Railway_stations/Railway Station And London Underground Station_1",
      "icon-allow-overlap" : true
    },
    "paint" : { }
  }, {
    "id" : "OS/Zoomstack/Airports",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Airports",
    "minzoom" : 8.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "icon-image" : "OS/Zoomstack/Airports",
      "icon-size" : {
        "stops" : [ [ 9.4488, 0.85 ], [ 10.4488, 0.85 ], [ 11.4488, 0.85 ], [ 12.4488, 0.85 ], [ 13.4488, 1 ], [ 14.4488, 1 ], [ 15.4488, 1 ], [ 16.4488, 1 ] ]
      },
      "icon-rotation-alignment" : "map",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#242424"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Greenspace:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Greenspace:1",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 3.33333,
      "circle-color" : "rgba(0,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Sites",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Sites",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Landform:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Landform:1",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Landcover:3",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Landcover:3",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Water:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Water:1",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Woodland:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Woodland:2",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Motorway Junctions",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Motorway Junctions",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 4,
      "circle-color" : "rgba(168,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Hamlet (Local)",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Hamlet (Local)",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Small Settlement",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Small Settlement",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Suburban Area:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Suburban Area:1",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Village:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Village:2",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Town:4",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Town:4",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/City:4",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "City:4",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Capital:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Capital:2",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/National Park:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "National Park:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Landform:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Landform:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Landcover:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Landcover:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Water:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Water:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Woodland:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Woodland:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Hamlet:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Hamlet:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Suburban Area:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Suburban Area:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Village:3",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Village:3",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Town:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Town:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/City:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "City:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Capital:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Capital:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/National Park:3",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "National Park:3",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Landcover:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Landcover:1",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Hamlet:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Hamlet:2",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Suburban Area:3",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Suburban Area:3",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Village:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Village:1",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Town:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Town:2",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/City:3",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "City:3",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Capital:4",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Capital:4",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/National Park:1",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "National Park:1",
    "maxzoom" : 9.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/Town:3",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Town:3",
    "maxzoom" : 9.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/City:2",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "City:2",
    "maxzoom" : 9.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/Capital:3",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Capital:3",
    "maxzoom" : 9.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/Country",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "Country",
    "maxzoom" : 9.6889,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2.66667,
      "circle-color" : "rgba(255,0,0,0)"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Arable Or Grazing Land/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#D6EDCF"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Bare Earth Or Grass",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulder/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulder/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulder/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Marsh/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Marsh/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Marsh/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Mixed Trees/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland And Scattered Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland Or  Marsh/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland Or  Marsh/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Heath Or Rough Grassland Or  Marsh/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Marsh/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Marsh/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Marsh/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Mud/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Mud/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Mud/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Mud And Sand Or Shingle/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Mud And Sand Or Shingle/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Mud And Sand Or Shingle/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Sand Or Shingle/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Sand Or Shingle/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Sand Or Shingle/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Mixed Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock And Scattered Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock and Heath Or Rough Grassland And Scattered Mixed Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Boulders Or Rock and Heath Or Rough Grassland And Scattered Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Boulders Or Rock and Heath Or Rough Grassland And Scattered Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scattered Boulders Or Scattered Rock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scattered Boulders Or Scattered Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scattered Boulders Or Scattered Rock/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scattered Boulders Or Scattered Rock And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 20 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scattered Boulders Or Scattered Rock And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 20 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scattered Boulders Or Scattered Rock And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 21 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 21 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Construction Site/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 22 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F8F6F0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Firing Point/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 23 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Floral Clock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 24 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Gallops/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 25 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Games Court/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 26 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 27 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 27 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 28 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 28 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Bouilders Or Rock And Scattered Mixed Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 29 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Bouilders Or Rock And Scattered Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 29 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Bouilders Or Rock And Scattered Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 30 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 30 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 31 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 31 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Mixed Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 32 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 32 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 33 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 33 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scattered Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 34 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 34 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Marsh And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Sand Or Shingle/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 35 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Sand Or Shingle/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 35 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Sand Or Shingle/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Boulders Or Scattered Rock/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 36 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Boulders Or Scattered Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 36 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Boulders Or Scattered Rock/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Boulders Or Scattered Rock And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 37 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Boulders Or Scattered Rock And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 37 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Boulders Or Scattered Rock And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 38 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 38 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 39 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 39 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Mixed Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 40 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 40 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Mixed Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 41 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Mixed Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 41 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Mixed Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 42 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 42 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Non-Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 43 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Non-Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 43 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Non-Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Rock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 44 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 44 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Rock/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Rock And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 45 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Rock And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 45 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scattered Rock And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 46 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 46 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Heath Or Rough Grassland And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Helipad/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 47 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Inspection Cover/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 48 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Landfill/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 49 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Livestock Pen/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 50 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Made Surface/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 51 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 52 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 52 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Marsh/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Heath Or Rough Grassland And Scattered Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 53 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Heath Or Rough Grassland And Scattered Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 53 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Marsh And Heath Or Rough Grassland And Scattered Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 54 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 54 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Marsh And Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Non-Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 55 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Non-Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 55 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Marsh And Non-Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Scattered Boulders Or Scattered Rock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 56 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Scattered Boulders Or Scattered Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 56 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Marsh And Scattered Boulders Or Scattered Rock/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 57 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Marsh And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 57 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Marsh And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mixed Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 58 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 58 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mixed Trees And Scattered Boulders Or Scattered Rock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 59 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mixed Trees And Scattered Boulders Or Scattered Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 59 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Mixed Trees And Scattered Boulders Or Scattered Rock/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mixed Trees And Scattered Boulders Or Scattered Rock And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 60 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mixed Trees And Scattered Boulders Or Scattered Rock And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 60 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Mixed Trees And Scattered Boulders Or Scattered Rock And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mixed Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 61 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mixed Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 61 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Mixed Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mud/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 62 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E8E4DD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Mud And Sand Or Shingle/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 63 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F4F0D3"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 64 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 64 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scattered Boulders Or Scattered Rock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 65 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scattered Boulders Or Scattered Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 65 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scattered Boulders Or Scattered Rock/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scattered Boulders Or Scattered Rock And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 66 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scattered Boulders Or Scattered Rock And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 66 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scattered Boulders Or Scattered Rock And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 67 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 67 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Non-Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Orchard/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 68 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Orchard/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 68 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Orchard/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Peat/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 69 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Quarry/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 70 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Residential Garden/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 71 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEEFDA"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Runway/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 72 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Saltmarsh/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 73 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Saltmarsh/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 73 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Saltmarsh/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Sand Or Shingle/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 74 ],
    "minzoom" : 16,
    "layout" : {
      "visibility" : "visible"
    },
    "paint" : {
      "fill-opacity" : 1,
      "fill-color" : "#f4f0d3",
      "fill-antialias" : true,
      "fill-translate" : [ 0, 0 ],
      "fill-translate-anchor" : "map"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 75 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 75 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 76 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 76 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Mixed Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 77 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Mixed Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 77 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Mixed Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Non-Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 78 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Non-Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 78 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scattered Non-Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 79 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 79 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Boulders Or Scattered Rock And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 80 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 80 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 81 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 81 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Mixed Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 82 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 82 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Mixed Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 83 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Mixed Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 83 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Mixed Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 84 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 84 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees /1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 85 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees /0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 85 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees /0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 86 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 86 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scattered Non-Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scree/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 87 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scree/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 87 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scree/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 88 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 88 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_land/Scrub/0"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Shellfish Farming on Mud And Sand Or Shingle/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 89 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F4F0D3"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Shellfish Farming on Sand Or Shingle/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 90 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F4F0D3"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Slipway/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 91 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Sloping Masonry/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 92 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Slurry Bed/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 93 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Spoil Heap/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 94 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Spreads/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 95 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAD3"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Steps/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 96 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Target/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 97 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Taxiway/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 98 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Tennis Court/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 99 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Vineyard/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 100 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Watercress Bed/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 101 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_land/Bare Earth Or Grass/outline",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_land",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 14.2401,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#686868",
      "line-dasharray" : [ 8, 16 ],
      "line-width" : 0.333333
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Buried Open Reservoir/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Buried Open Water Tank/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Canal/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Canal And Reeds/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Canal Feeder/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Cascade/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Collects/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/wtr_fts_water/Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Cooling Pond/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Dew Pond/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Drain/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Fish Ladder/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Fish Lock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Fish Trap/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Leat/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Lock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Mill Leat/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Mineral Spring/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Mixed Trees In Water/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Moat/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Non-Coniferous Trees In Water/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 20 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Open Reservoir/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 21 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Open Reservoir And Reeds/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 22 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Open Reservoir With Solar Panels/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 23 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Open Tank Reservoir/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 24 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Open Water Tank/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 25 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Overflow/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 26 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Oyster Pit/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 27 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Paddling Pool/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 28 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Reed Bed For Waste Water/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 29 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Reeds In Water /1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 30 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Reeds In Watercourse/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 31 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Scattered Coniferous Trees In Water/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 32 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Scattered Coniferous Trees In Water And Reeds/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 33 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Scattered Mixed Trees In Water/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 34 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Scattered Mixed Trees In Water And Reeds/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 35 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Scattered Non-Coniferous Trees In Water/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 36 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Scattered Non-Coniferous Trees In Water And Reeds/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 37 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4F3F4"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Sea/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 38 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Settling Pond/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 39 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Sinks/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 40 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Spreads/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 41 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Spring/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 42 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Spring And Trough/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 43 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Spring As Source Of Watercourse/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 44 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Static Water As Source Of Watercourse/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 45 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Still Water/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 46 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Still Water With Solar Panels/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 47 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Swimming Pool/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 48 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Watercourse/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 49 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Watercress Bed/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 50 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/wtr_fts_water/Waterfall/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_water",
    "filter" : [ "==", "_symbol", 51 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Flood Controlling",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Flood Controlling"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Flood Or Water Controlling",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Flood Or Water Controlling"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Historic Purpose",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Historic Purpose"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Mineral Or Fuel Extraction",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Mineral Or Fuel Extraction"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Other Built Environment",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Other Built Environment"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Screening",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Screening"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Transport",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Transport"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Unknown Purpose",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Unknown Purpose"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Artificial Slope For Water Controlling",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Artificial Slope For Water Controlling"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Burial Mound",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Burial Mound"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Cliff",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Cliff"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Coastal Slope",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Coastal Slope"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landform/Ravine Slope",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landform",
    "filter" : [ "==", "_symbol", 20 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/lnd_fts_landform/Ravine Slope"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Aqueduct/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Breakwater/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Bridge/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#BDBDBD"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Clapper Bridge/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Dam/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Footbridge/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#A3A3A3"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Leisure Pier/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Lift Bridge/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Sluice/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Swing Bridge/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Tanker Berthing/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Transporter Bridge/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Underpass/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DDE6D5"
    }
  }, {
    "id" : "OS/NGD/str_fts_compoundstructure/Viaduct/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_compoundstructure",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#B3B3B3"
    }
  }, {
    "id" : "OS/NGD/wtr_ntwk_waterlink",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "wtr_ntwk_waterlink",
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AADEEF",
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Central Reservation/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Cycle Way/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Escape Lane/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Ford/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Lay-by/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Level Crossing/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Path",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Path And Steps/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Path On Pipe/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Pavement/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Pavement And Steps/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Pedestrian Crossing/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Road",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Road Turntable/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Roofed Path/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Sand Drag/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DDE6D5"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Shared Use Carriageway/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Towing Path/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Track/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Traffic Calming/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Transport Curtilage /1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 20 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DDE6D5"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Travelling Walkway/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 21 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Vehicle Dip/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 22 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Path/outline",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 14.2401,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#686868",
      "line-dasharray" : [ 8, 16 ],
      "line-width" : 0.333333
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadtrackorpath/Road/outline",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadtrackorpath",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 14.2401,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#817E79",
      "line-dasharray" : [ 6, 8 ],
      "line-width" : 0.666667
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Bare Earth Or Grass/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCE5D3"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Heath Or Rough Grassland/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Heath Or Rough Grassland/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Heath Or Rough Grassland/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Heath Or Rough Grassland And Scrub/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Heath Or Rough Grassland And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Heath Or Rough Grassland And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Made Surface/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CCCBCB"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Mixed Trees/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Mixed Trees And Scrub/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Mixed Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Mixed Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Non-Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Non-Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Non-Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Railway Traverse/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Rock/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Rock/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Sand Drag/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F4F0D3"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Scattered Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Scattered Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Mixed Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Mixed Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Scattered Mixed Trees/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Mixed Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Mixed Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Scattered Mixed Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Non-Coniferous Trees/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Non-Coniferous Trees/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Scattered Non-Coniferous Trees/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Non-Coniferous Trees And Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CEE6BD"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scattered Non-Coniferous Trees And Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Scattered Non-Coniferous Trees And Scrub/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scrub/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E2EFCE"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Scrub/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/trn_fts_rail/Scrub/0"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Sloping Masonry/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 20 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/trn_fts_rail/Turntable/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_rail",
    "filter" : [ "==", "_symbol", 21 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CCCBCB"
    }
  }, {
    "id" : "OS/NGD/bld_fts_buildingpart",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "bld_fts_buildingpart",
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Air Traffic Control Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Aircraft Landing Light",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Aircraft Navigation Beacon",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Arch",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Bandstand",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Bell And Light",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Bell Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Boat Rollers",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Boom",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Boulder Structure/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Boulder Structure/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/str_fts_structure/Boulder Structure/0"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Boulders/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Boulders/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/str_fts_structure/Boulders/0"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Broch",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Burial Chamber",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Buried Covered Reservoir",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Buried Open Reservoir",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Buried Open Storage Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Buried Storage Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Butt",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Cable Gantry",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Cairn",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Caisson",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 20 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Capstan",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 21 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Chamber",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 22 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Chambered Cairn",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 23 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Chimney",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 24 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Clock",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 25 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Clock Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 26 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Conveyor",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 27 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Cooling Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 28 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Crane",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 29 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Cross",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 30 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Cross And Fixed Structure",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 31 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Cross Base",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 32 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Daymark",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 33 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Daymark and Light",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 34 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Diving Platform",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 35 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Dolphin",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 36 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Double Wall/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 37 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Dovecot",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 38 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Dry Open Tank Reservoir",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 39 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Dry Reservoir",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 40 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Dry Weir",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 41 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Electricity Metal Monopole",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 42 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Electricity Pylon",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 43 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Empty Dew Pond",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 44 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF",
      "fill-outline-color" : "#7ED2E0"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Escalator/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 45 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Fish Ladder",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 46 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Fish Trap",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 47 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Fishing Platform",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 48 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Fixed Structure/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 49 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Flare Stack",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 50 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Floating Crane",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 51 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Floating Structure",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 52 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Floating Structure With Light",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 53 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Flood Controlling Wall",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 54 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Flood Or Water Controlling Wall",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 55 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Flue",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 56 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Fog Horn",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 57 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Fountain",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 58 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Gantry",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 59 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Gas Holder",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 60 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Gateway",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 61 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Gazebo",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 62 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Glasshouse/3",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 63 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F3F9F4"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Glasshouse/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 63 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#96AB96"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Glasshouse/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 63 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#96AB96"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Glasshouse/0",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 63 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Grandstand",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 64 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Gravestone",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 65 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Grid",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 66 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAD3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Groyne",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 67 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAD3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Hide",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 68 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Historic Battery",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 69 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Historic Vessel",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 70 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Hoist",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 71 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Holed Stone",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 72 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Hopper",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 73 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Hydraulic Ram",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 74 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Inscribed Rock/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 75 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Inscribed Rock/1",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 75 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#6E6E6E",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Inscribed Rock/0",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 75 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-pattern" : "OS/NGD/str_fts_structure/Inscribed Rock/0"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Kiln",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 76 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Lattice Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 77 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#95968F"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Leat",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 78 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Lighting Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 79 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Lock",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 80 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Lock Gate",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 81 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Made Sealed Surface Covered with Solar Panels",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 82 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Made Unsealed Surface Covered with Solar Panels ",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 83 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Marked Rock",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 84 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Marked Stone",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 85 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Market Cross",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 86 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Mast",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 87 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Maze",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 88 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Memorial Wall",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 89 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Meterological Station",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 90 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Mine Shaft",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 91 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Motor Vehicle Weighbridge",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 92 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#FFFFFF"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Mound Of Earth",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 93 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Moveable Glasshouse",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 94 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Moveable Structure",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 95 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Navigation Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 96 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Obelisk",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 97 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Observation Platform",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 98 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Open Sludge Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 99 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Open Slurry Storage Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 100 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Open Storage Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 101 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Ornamental Structure",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 102 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Outfall",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 103 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Overflow",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 104 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Paddling Pool",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 105 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAD3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Partially Buried Reservoir",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 106 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Partially Buried Slurry Storage Tank ",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 107 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Partially Buried Storage Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 108 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Partially Buried Storage Tank ",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 109 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Path On Lock Gate",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 110 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Pillar",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 111 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Pipe Bridge",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 112 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Pipeline",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 113 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Plinth",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 114 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Post And Stone",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 115 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Pump",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 116 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Pump Waste Water",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 117 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Pump Water Controlling",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 118 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Pump Water Distribution",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 119 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Radar Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 120 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Radio Telescope",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 121 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Rail Gantry",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 122 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CCCBCB"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Rail Signal Gantry",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 123 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CCCBCB"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Rail Signal Light",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 124 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CCCBCB"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Rail Vehicle Weighbridge",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 125 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CCCBCB"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Remains Of Cairn",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 126 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Remains Of Chambered Cairn",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 127 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Remains Of Cross",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 128 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Retaining Wall/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 129 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Road Gantry",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 130 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Rock Shelter",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 131 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAE4"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Conveyor",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 132 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Fish Trap",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 133 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Hopper",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 134 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Reservoir",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 135 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#CCCBCB"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Rowing Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 136 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Sludge Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 137 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Slurry Storage Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 138 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Storage Tank",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 139 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Roofed Telescope",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 140 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Ruined Structure",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 141 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Ruined Supported Structure",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 142 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Ruined Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 143 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Ruined Windmill",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 144 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Satellite Dish",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 145 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Sea Wall",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 146 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Seat",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 147 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Shaft",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 148 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Shelter",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 149 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Shooting Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 150 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Silo",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 151 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Siren",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 152 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Slipway",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 153 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAD3"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Sloping Masonry/2",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 154 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEEFDA"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Solar Panels",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 155 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Solar Panels On Bare Earth Or Grass",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 156 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Source Of Watercourse",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 157 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Speakers Platform",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 158 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Spring",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 159 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Stand",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 160 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Standing Stone",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 161 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Statue",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 162 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Steps",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 163 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCDCDB",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Stone",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 164 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E4EFDA",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Stone Pillar",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 165 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Supported Conveyor",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 166 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Supported Flue Pipe",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 167 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Supported Structure",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 168 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAD3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Surge Shaft",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 169 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Swimming Platform",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 170 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Swimming Pool",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 171 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EAEAD3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Target",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 172 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Telecommunications Mast",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 173 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#EEE8D3",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Telecommunications Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 174 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Terraces",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 175 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#F2F2E9",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Tide Gauge",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 176 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Toboggan Run",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 177 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Tomb",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 178 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 179 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Travelling Conveyor",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 180 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Travelling Crane",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 181 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Travelling Radio Telescope",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 182 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Travelling Structure",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 183 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Trough",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 184 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Upper Level Of Communication",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 185 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Vehicle Dip",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 186 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Ventilation Shaft",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 187 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/War Memorial",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 188 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/War Memorial Wall",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 189 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Warning Light",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 190 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Water Point",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 191 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Water Storage Tank On Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 192 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Water Tower",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 193 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#DCD7C6",
      "fill-outline-color" : "#BBB49C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Waterwheel",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 194 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Weir/1",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 195 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Well",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 196 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Well As Spring",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 197 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#AADEEF"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Wind Pump",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 198 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#6E6E6E"
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/Wind Turbine",
    "type" : "fill",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure",
    "filter" : [ "==", "_symbol", 199 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "fill-color" : "#E7C9C8",
      "fill-outline-color" : "#7A7977"
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Aerial Walkway",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 8, 5 ],
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Baulk",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 1, 3 ],
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Boom",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Bottom Step Tread",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#B2B1B1",
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Breakwater",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Broken Feature",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 2, 4 ],
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Built Obstruction",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949290",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Butt",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Cable Bridge Or Gantry",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 8 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Cable Car",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 9 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Cable Way",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 10 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Cattle Grid",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 11 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 8, 16 ],
      "line-width" : 0.333333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Cattle Grid And Gate",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 12 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 8, 16 ],
      "line-width" : 0.333333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Chair Lift",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 13 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Conveyor",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 14 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Crane On Gantry",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 15 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Culvert Entrance",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 16 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7ED2E0",
      "line-width" : 0.2
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Culvert Entrance And Issues",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 17 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7ED2E0",
      "line-width" : 0.2
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Culvert Entrance And Outfall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 18 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7ED2E0",
      "line-width" : 0.2
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Culvert Entrance And Spring",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 19 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7ED2E0",
      "line-width" : 0.2
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Dam",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 20 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Dry Leat",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 21 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 20, 40 ],
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Dry Weir",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 22 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7ED2E0",
      "line-width" : 0.2
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Electricity Transmission Lines",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 23 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Fish Ladder Rung",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 24 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7ED2E0",
      "line-width" : 0.2
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Floating Structure",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 25 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Flood Controlling Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 26 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Flood Gate",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 27 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Flood Or Water Controlling Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 28 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Flue",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 29 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#B0B0B0",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Folly",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 30 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 8, 16 ],
      "line-width" : 0.333333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Gantry",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 31 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "rgba(174,180,166,0.99)",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Gate On Bottom Step Tread",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 32 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Gate On Top Step Tread",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 33 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Gate or Barrier",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 34 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Groyne",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 35 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Hide",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 36 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Intermediate Step Tread",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 37 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#B2B1B1",
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Leading Step Tread",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 38 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#B2B1B1",
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Lighting Gantry",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 39 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 40, 25 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Line Of Fence Posts",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 40 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "symbol-placement" : "line",
      "icon-image" : "OS/NGD/str_fts_structureline/Line Of Fence Posts",
      "symbol-spacing" : 8,
      "icon-rotation-alignment" : "map",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#8C8C8C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Line Of Posts",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 41 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "symbol-placement" : "line",
      "icon-image" : "OS/NGD/str_fts_structureline/Line Of Posts",
      "symbol-spacing" : 8,
      "icon-rotation-alignment" : "map",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#8C8C8C"
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Loading Gauge",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 42 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 8, 16 ],
      "line-width" : 0.333333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Lock Gate",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 43 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Natural Subterranean Passage Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 44 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Natural Subterranean Passage Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 45 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 13.3333, 13.3333 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Outfall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 46 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Overflow",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 47 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 10, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Pedestrian Tunnel Or Subway Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 48 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Pedestrian Tunnel Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 49 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 13.3333, 13.3333 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Pipe Bridge",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 50 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 40, 25 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Pipeline",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 51 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Rail Gantry",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 52 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 26.6667, 16.6667 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Rail Signal Gantry",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 53 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 26.6667, 16.6667 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Rail Tunnel Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 54 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Rail Tunnel Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 55 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 13.3333, 13.3333 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Retaining Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 56 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Road Gantry",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 57 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 26.6667, 16.6667 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Road Tunnel Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 58 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 13.3333, 13.3333 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Road Tunnel Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 59 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Roofed Conveyor",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 60 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Sea Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 61 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Shelter",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 62 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Ski Tow",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 63 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 26.6667, 16.6667 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Sloping Masonry",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 65 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Sluice Gate",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 66 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Stone Row",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 67 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Subway Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 68 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 13.3333, 13.3333 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Supported Conveyor",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 69 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 17.7778, 11.1111 ],
      "line-width" : 0.6
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Top Step Tread",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 70 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#B2B1B1",
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Travelling Crane Rail",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 71 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Tube Or Metro Tunnel Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 72 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Tube Or Metro Tunnel Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 73 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Underground Conduit Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 74 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Underground Conduit Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 75 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Underground Flood Relief Channel Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 76 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Underground Flood Relief Channel Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 77 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Underpass Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 78 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Vertical Cliff",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 79 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Vertical Cliff On Built Feature",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 80 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/War Memorial",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 81 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/War Memorial Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 82 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Water Monitoring Device",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 83 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 26.6667, 16.6667 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Water Transport Tunnel Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 84 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Water Transport Tunnel Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 85 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Watercourse Tunnel Portal",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 86 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Watercourse Tunnel Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 87 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#4B4444",
      "line-dasharray" : [ 20, 20 ],
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Weir",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 88 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/str_fts_structureline/Zip Line",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structureline",
    "filter" : [ "==", "_symbol", 89 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#AEB4A6",
      "line-dasharray" : [ 26.6667, 16.6667 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/str_fts_fieldboundary/Hedge",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_fieldboundary",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#8BAE8B",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_fieldboundary/Other",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_fieldboundary",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949290",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_fieldboundary/Tree Canopy",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_fieldboundary",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#8BAE8B",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_fieldboundary/Unknown",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_fieldboundary",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949290",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_fieldboundary/Wall",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_fieldboundary",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949290",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/str_fts_fieldboundary/Wooded Strip",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "str_fts_fieldboundary",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#8BAE8B",
      "line-width" : 0.266667
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landformline/Base Or Side Of Cliff",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landformline",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#CCBEB4",
      "line-dasharray" : [ 1, 3 ],
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landformline/Bottom Or Side Of Slope",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landformline",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#BEBEB4",
      "line-dasharray" : [ 1, 3 ],
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landformline/Cliff Edge",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landformline",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#CCBEB4",
      "line-dasharray" : [ 1, 3 ],
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landformline/Ridge Or Rock Line",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landformline",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#BEBEB4",
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landformline/Side Of Natural Arch",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landformline",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#969696",
      "line-dasharray" : [ 1, 3 ],
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landformline/Top Of Slope",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landformline",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#BEBEB4",
      "line-dasharray" : [ 2, 4 ],
      "line-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadline/Sloping Masonry: Central Reservation",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadline",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-width" : 0.133333
    }
  }, {
    "id" : "OS/NGD/trn_fts_roadline/Traffic Calming",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_roadline",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#BFBFBF",
      "line-dasharray" : [ 4, 4 ],
      "line-width" : 0.666667
    }
  }, {
    "id" : "OS/NGD/trn_fts_cartographicraildetail/Railway Buffer",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_cartographicraildetail",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949197",
      "line-width" : 0.466667
    }
  }, {
    "id" : "OS/NGD/trn_fts_cartographicraildetail/Railway Rail",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "trn_fts_cartographicraildetail",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#949197",
      "line-width" : 0.8
    }
  }, {
    "id" : "OS/NGD/trn_ntwk_pathlink/Path",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "trn_ntwk_pathlink",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-dasharray" : [ 10, 6.66667 ],
      "line-width" : 0.4
    }
  }, {
    "id" : "OS/NGD/trn_ntwk_pathlink/Path With Ford",
    "type" : "line",
    "source" : "ngd-base",
    "source-layer" : "trn_ntwk_pathlink",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "line-cap" : "round",
      "line-join" : "round"
    },
    "paint" : {
      "line-color" : "#7A7977",
      "line-dasharray" : [ 6, 4 ],
      "line-width" : 0.666667
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/Boulder",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "filter" : [ "==", "_symbol", 0 ],
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : {
      "icon-image" : "OS/NGD/lnd_fts_landpoint/Boulder",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#717171"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/Coniferous Tree",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "filter" : [ "==", "_symbol", 1 ],
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : {
      "icon-image" : "OS/NGD/lnd_fts_landpoint/Coniferous Tree",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#717171"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/Coniferous Tree As Boundary Marker",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "filter" : [ "==", "_symbol", 2 ],
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : {
      "icon-image" : "OS/NGD/lnd_fts_landpoint/Coniferous Tree As Boundary Marker",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#717171"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/Fossil Tree",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "filter" : [ "==", "_symbol", 3 ],
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2,
      "circle-color" : "#4E4E4E",
      "circle-stroke-color" : "rgba(0,0,0,0)"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/Non-Coniferous Tree",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "filter" : [ "==", "_symbol", 4 ],
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : {
      "icon-image" : "OS/NGD/lnd_fts_landpoint/Non-Coniferous Tree",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#717171"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/Non-Coniferous Tree As Boundary Marker",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "filter" : [ "==", "_symbol", 5 ],
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : {
      "icon-image" : "OS/NGD/lnd_fts_landpoint/Non-Coniferous Tree As Boundary Marker",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#717171"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/Rock",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "filter" : [ "==", "_symbol", 6 ],
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : {
      "icon-image" : "OS/NGD/lnd_fts_landpoint/Rock",
      "icon-allow-overlap" : true
    },
    "paint" : {
      "icon-color" : "#717171"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/Tree Stump",
    "type" : "circle",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "filter" : [ "==", "_symbol", 7 ],
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : { },
    "paint" : {
      "circle-radius" : 2,
      "circle-color" : "#4E4E4E",
      "circle-stroke-color" : "rgba(0,0,0,0)"
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Greenspace:1/label/Greenspace Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Greenspace:1",
    "minzoom" : 14.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-letter-spacing" : 0.05,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#438519",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Sites/label/Sites Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Sites",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-letter-spacing" : 0.05,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#A79720",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Landform:1/label/Landform Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Landform:1",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12.6667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#AF7631",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Landform:2/label/Landform District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Landform:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#AF7631",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Landcover:2/label/Landcover District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Landcover:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#AF9031",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Landcover:3/label/Landcover Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Landcover:3",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12.6667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#AF9031",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Water:2/label/Water District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Water:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#318FAE",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Water:1/label/Water Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Water:1",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#318FAE",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Woodland:1/label/Woodland District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Woodland:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#599C30",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Woodland:2/label/Woodland Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Woodland:2",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#599C30",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Local Road 2800-22400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 14 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16.5893,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#737373",
      "text-halo-color" : "rgba(255,255,255,0.99)",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Local Road 22400-44800",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 15 ],
    "minzoom" : 12.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#737373",
      "text-halo-color" : "rgba(255,255,255,0.99)",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/label/Station names 22400-89600",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_label_class1", 1 ],
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-anchor" : "top",
      "text-offset" : {
        "property" : "_symbol",
        "type" : "categorical",
        "default" : [ 0, 0.111111 ],
        "stops" : [ [ 0, [ 0, 0.70907 ] ], [ 1, [ 0, 0.43727 ] ], [ 2, [ 0, 0.68761 ] ], [ 3, [ 0, 0.707752 ] ], [ 4, [ 0, 0.703572 ] ], [ 5, [ 0, 0.488132 ] ] ]
      },
      "text-letter-spacing" : 0.05,
      "text-field" : "{_name1}",
      "text-optional" : true
    },
    "paint" : {
      "text-halo-color" : "#FAFAF3",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Minor Road 2800-22400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 12 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16.5893,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#808080",
      "text-halo-color" : "rgba(255,255,255,0.99)",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Railway_stations/label/Station names 2800-22400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Railway_stations",
    "filter" : [ "==", "_label_class", 0 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-anchor" : "top",
      "text-offset" : {
        "property" : "_symbol",
        "type" : "categorical",
        "default" : [ 0, 0.1 ],
        "stops" : [ [ 0, [ 0, 0.638163 ] ], [ 1, [ 0, 0.393543 ] ], [ 2, [ 0, 0.618849 ] ], [ 3, [ 0, 0.636977 ] ], [ 4, [ 0, 0.633215 ] ], [ 5, [ 0, 0.439319 ] ] ]
      },
      "text-letter-spacing" : 0.05,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-halo-color" : "#FAFAF3",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Minor Road 22400-89600",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 13 ],
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 11.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#666666",
      "text-halo-color" : "rgba(255,255,255,0.99)",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Small Settlement/label/Small Settlement Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Small Settlement",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#725F17",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Landcover:1/label/Landcover Regional",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Landcover:1",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#AF9031",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 0.755867
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Hamlet (Local)/label/Hamlet Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Hamlet (Local)",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 17.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#655314",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Hamlet:1/label/Hamlet District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Hamlet:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#655314",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Hamlet:2/label/Hamlet Regional",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Hamlet:2",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#655314",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Suburban Area:1/label/Suburban Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Suburban Area:1",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 15.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#725F17",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Suburban Area:3/label/Suburban Regional",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Suburban Area:3",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#725F17",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Suburban Area:2/label/Suburban District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Suburban Area:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#725F17",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/A & B Road 2800-11200",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 7 ],
    "minzoom" : 14.6889,
    "maxzoom" : 16,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Bold" ],
      "text-size" : 13.3333,
      "text-letter-spacing" : 0.05,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#737373",
      "text-halo-color" : "#FFFFFF",
      "text-halo-width" : 2.13333
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/A & B Road 11200-22400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 8 ],
    "minzoom" : 13.6889,
    "maxzoom" : 14.6888,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-letter-spacing" : 0.05,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#737373",
      "text-halo-color" : "#FFFFFF",
      "text-halo-width" : 2.13333
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/A & B Road 22400-358400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 9 ],
    "minzoom" : 9.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 11.3333,
      "text-letter-spacing" : 0.05,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#737373",
      "text-halo-color" : "#FFFFFF",
      "text-halo-width" : 1.6
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Village:2/label/Village Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Village:2",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 16.6667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#655314",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.88973
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/A & B Road Name 2800-22400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 10 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16.5893,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#808080",
      "text-halo-color" : "rgba(255,255,255,0.99)",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Village:3/label/Village District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Village:3",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#655314",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.88973
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/A & B Road Name 22400-89600",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 11 ],
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 11.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#666666",
      "text-halo-color" : "rgba(255,255,255,0.99)",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Village:1/label/Village Regional",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Village:1",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#655314",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.13387
    }
  }, {
    "id" : "OS/Zoomstack/Airports/label/Airport names 22400-179200",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Airports",
    "filter" : [ "==", "_label_class1", 1 ],
    "minzoom" : 10.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12.6667,
      "text-anchor" : "top",
      "text-offset" : [ 0, 0.882306 ],
      "text-field" : "{_name1}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#303030",
      "text-halo-color" : "#F4F4EE",
      "text-halo-width" : 1.51181
    }
  }, {
    "id" : "OS/Zoomstack/Airports/label/Airport names 2800-22400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Airports",
    "filter" : [ "==", "_label_class", 0 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 14,
      "text-anchor" : "top",
      "text-offset" : [ 0, 0.798277 ],
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#303030",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/National Park:2/label/National Park District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "National Park:2",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 14.6667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#599C30",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 2.26773
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Motorway Junctions/label/Motorway Junction Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Motorway Junctions",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Bold" ],
      "text-size" : 14,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#FFFFFF",
      "text-halo-color" : "#1484A3",
      "text-halo-width" : 3.33333
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Town:4/label/Town Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Town:4",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 19.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#372D0B",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 2.26773
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Town:1/label/Town District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Town:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 16.6667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#372D0B",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.73333
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Town:2/label/Town Regional",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Town:2",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#372D0B",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/Town:3/label/Town National",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Town:3",
    "minzoom" : 6.6889,
    "maxzoom" : 9.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12.2667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#796315",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/National Park:3/label/National Park Regional",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "National Park:3",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 14.6667,
      "text-field" : "{_name}",
      "text-allow-overlap" : true,
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#599C30",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/National Park:1/label/National Park National",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "National Park:1",
    "minzoom" : 6.6889,
    "maxzoom" : 9.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#599C30",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/City:4/label/City Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "City:4",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 21.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#342A07",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 3.0236
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Primary 2800-22400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 3 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Bold" ],
      "text-size" : 13.3333,
      "text-letter-spacing" : 0.1,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#FCFDFF",
      "text-halo-color" : "#77C776",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/City:1/label/City District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "City:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 17.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#342A07",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 2.26667
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Primary 22400-179200",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 4 ],
    "minzoom" : 10.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Bold" ],
      "text-size" : 12,
      "text-letter-spacing" : 0.1,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#FCFDFF",
      "text-halo-color" : "#77C776",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/City:3/label/City Regional",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "City:3",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 17.3333,
      "text-field" : "{_name}",
      "text-allow-overlap" : true,
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#342A07",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Primary 179200-716800",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 5 ],
    "minzoom" : 8.6889,
    "maxzoom" : 10.6889,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Bold" ],
      "text-size" : 11.3333,
      "text-letter-spacing" : 0.1,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#FCFDFF",
      "text-halo-color" : "#77C776",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/City:2/label/City National",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "City:2",
    "minzoom" : 5.6889,
    "maxzoom" : 9.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#342A07",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Primary Name 2800-44800",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 6 ],
    "minzoom" : 12.6889,
    "maxzoom" : 16,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-letter-spacing" : 0.1,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#FCFDFF",
      "text-halo-color" : "#77C776",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/Local/Capital:2/label/Capital Local",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Capital:2",
    "minzoom" : 13.6889,
    "maxzoom" : 16.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 24.6667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#342A07",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 3.0236
    }
  }, {
    "id" : "OS/Zoomstack/Names/District/Capital:1/label/Capital District",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Capital:1",
    "minzoom" : 11.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 20,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#342A07",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 3.0236
    }
  }, {
    "id" : "OS/Zoomstack/Names/Regional/Capital:4/label/Capital Regional",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Capital:4",
    "minzoom" : 9.6889,
    "maxzoom" : 11.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 18.6667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#342A07",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/Capital:3/label/Capital National",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Capital:3",
    "filter" : [ "==", "_label_class", 0 ],
    "minzoom" : 5.6889,
    "maxzoom" : 9.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#342A07",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Motorway 2800-22400",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 0 ],
    "minzoom" : 13.6889,
    "maxzoom" : 16.5893,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Bold" ],
      "text-size" : 13.3333,
      "text-letter-spacing" : 0.1,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#FCFDFF",
      "text-halo-color" : "#08B7E7",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/Country/label/Country National",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Country",
    "filter" : [ "==", "_label_class", 0 ],
    "minzoom" : 5.6889,
    "maxzoom" : 9.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 21.3333,
      "text-letter-spacing" : 0.75,
      "text-field" : "{_name}",
      "text-allow-overlap" : true,
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "rgba(54,44,7,0.5)",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Motorway 22400-179200",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 1 ],
    "minzoom" : 10.6889,
    "maxzoom" : 13.6889,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Bold" ],
      "text-size" : 12,
      "text-letter-spacing" : 0.1,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#FCFDFF",
      "text-halo-color" : "#08B7E7",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Roads/label/Motorway 179200-2867200",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Roads/label",
    "filter" : [ "==", "_label_class", 2 ],
    "minzoom" : 6.6889,
    "maxzoom" : 10.6889,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Bold" ],
      "text-size" : 11.3333,
      "text-letter-spacing" : 0.1,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#FCFDFF",
      "text-halo-color" : "#08B7E7",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/NGD/gnm_fts_namedpoint/label/Water text",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "gnm_fts_namedpoint",
    "filter" : [ "==", "_label_class", 0 ],
    "minzoom" : 16.5894,
    "maxzoom" : 17.5894,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#318FAE",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/wtr_fts_waterpoint/label/Class 1",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "wtr_fts_waterpoint",
    "minzoom" : 16.5894,
    "maxzoom" : 20,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 10.6667,
      "text-anchor" : "bottom-left",
      "text-justify" : "left",
      "text-offset" : [ 0.0883883, 0.211612 ],
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#318FAE",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/trn_ntwk_path/label/Class 1",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "trn_ntwk_path/label",
    "minzoom" : 16.5894,
    "maxzoom" : 20,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 9.33333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#766B45",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/trn_ntwk_road/label/Class 1",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "trn_ntwk_road/label",
    "minzoom" : 16.5894,
    "maxzoom" : 20,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 9.33333,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#655314",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/label/Class 1",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure/label",
    "filter" : [ "all", [ "==", "_label_class", 0 ], [ "==", "$type", "LineString" ] ],
    "minzoom" : 16.5894,
    "maxzoom" : 20,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Regular" ],
      "text-size" : 9.33333,
      "text-letter-spacing" : 0.09,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#686868",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/str_fts_structure/label/Class 1/point",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "str_fts_structure/label",
    "filter" : [ "all", [ "==", "_label_class", 0 ], [ "==", "$type", "Point" ] ],
    "minzoom" : 16.5894,
    "maxzoom" : 20,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 9.33333,
      "text-letter-spacing" : 0.09,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#686868",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/wtr_ntwk_waterlinkset/label/Class 1",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "wtr_ntwk_waterlinkset/label",
    "minzoom" : 16,
    "maxzoom" : 20,
    "layout" : {
      "symbol-placement" : "line",
      "symbol-spacing" : 1000,
      "text-font" : [ "Arial Italic" ],
      "text-size" : 12,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#318FAE",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/Country/label/Country National 1:5.7m+",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Country",
    "filter" : [ "==", "_label_class1", 1 ],
    "maxzoom" : 5.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-letter-spacing" : 0.5,
      "text-field" : "{_name1}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "rgba(54,44,7,0.5)",
      "text-halo-color" : "#F5F5F0",
      "text-halo-width" : 1.51187
    }
  }, {
    "id" : "OS/Zoomstack/Names/National/Capital:3/label/Capital National 1:5.7m+",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "Capital:3",
    "filter" : [ "==", "_label_class1", 1 ],
    "maxzoom" : 5.6889,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-anchor" : "bottom-left",
      "text-justify" : "left",
      "text-offset" : [ 0.270711, 0.0292893 ],
      "text-field" : "{_name1}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "rgba(52,42,7,0.75)"
    }
  }, {
    "id" : "OS/NGD/lnd_fts_landpoint/label/Fossil tree labels",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "lnd_fts_landpoint",
    "minzoom" : 17.5894,
    "maxzoom" : 20,
    "layout" : {
      "text-font" : [ "Times New Roman Italic" ],
      "text-size" : 12,
      "text-anchor" : "left",
      "text-justify" : "left",
      "text-offset" : {
        "property" : "_symbol",
        "type" : "categorical",
        "default" : [ 0.333333, 0 ],
        "stops" : [ [ 0, [ 0.942908, 0 ] ], [ 1, [ 0.818519, 0 ] ], [ 2, [ 0.818519, 0 ] ], [ 3, [ 0.5, 0 ] ], [ 4, [ 0.818136, 0 ] ], [ 5, [ 0.818136, 0 ] ], [ 6, [ 1.01673, 0 ] ], [ 7, [ 0.5, 0 ] ] ]
      },
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#717171"
    }
  }, {
    "id" : "OS/NGD/lus_fts_site/label/Class 1",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "lus_fts_site/label",
    "minzoom" : 16.5894,
    "maxzoom" : 20,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 10.6667,
      "text-field" : "{_name}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#847028",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/gnm_fts_namedpoint/label/Manmade features text",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "gnm_fts_namedpoint",
    "filter" : [ "==", "_label_class2", 2 ],
    "minzoom" : 16.5894,
    "maxzoom" : 20,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-anchor" : "bottom-left",
      "text-justify" : "left",
      "text-offset" : [ 0.0707107, 0.229289 ],
      "text-field" : "{_name2}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#655314",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  }, {
    "id" : "OS/NGD/gnm_fts_namedpoint/label/Natural features text",
    "type" : "symbol",
    "source" : "ngd-base",
    "source-layer" : "gnm_fts_namedpoint",
    "filter" : [ "==", "_label_class1", 1 ],
    "minzoom" : 16.5894,
    "maxzoom" : 20,
    "layout" : {
      "text-font" : [ "Arial Regular" ],
      "text-size" : 13.3333,
      "text-anchor" : "bottom-left",
      "text-justify" : "left",
      "text-offset" : [ 0.0707107, 0.229289 ],
      "text-field" : "{_name1}",
      "text-optional" : true
    },
    "paint" : {
      "text-color" : "#296314",
      "text-halo-color" : "rgba(255,255,255,0.35)",
      "text-halo-width" : 1.33333
    }
  } ]
}"""
