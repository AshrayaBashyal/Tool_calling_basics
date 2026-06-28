tools = [
    {
        "type" : "function",
        "function" : {
            "name" : "add",
            "description" : "Adds two integers.",
            "parameters" : {
                "type" : "object",
                "properties" : {  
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
