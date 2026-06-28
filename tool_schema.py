tools = [
    {
        "type" : "function",
        "function" : {
            "name" : "add",
            "description" : "Adds two integers.",
            "parameters" : {
                "type" : "object",
                "propertis" : {
                    "a" : {
                        "type" : "integer"
                    },
                    "b" : {
                        "type" : "integer"
                    }
                }, 
                "required" : ["a", "b"]
            }
        }
    }
]