// Standalone HMGCC Co-Creation BAML Client Configuration
//
// Canonical 3-Tier Chain:
//   Tier 1 (Zone A Dev/Synthesis): Google AI Ultra (Carbon / Neon / Hydrogen)
//   Tier 2 (Zone A Cloud Fallback): Vertex AI Gemini 3.5 Flash
//   Tier 3 (Zone B Air-Gap Runtime): Local Unsloth Studio Gemma 4 (:8888/v1)

retry_policy Tier1Retry {
  max_retries 2
  strategy {
    type exponential_backoff
    delay_ms 500
    multiplier 2
    max_delay_ms 8000
  }
}

retry_policy Tier2Retry {
  max_retries 2
  strategy {
    type constant_delay
    delay_ms 1000
  }
}

retry_policy Tier3LocalRetry {
  max_retries 2
  strategy {
    type constant_delay
    delay_ms 800
  }
}

client<llm> GoogleAIUltraCarbonLeaf {
  provider "openai-generic"
  options {
    base_url "https://generativelanguage.googleapis.com/v1beta/openai"
    api_key env.GEMINI_API_KEY
    model "gemini-4-carbon-aistudio"
    temperature 0.1
    top_p 0.95
  }
  retry_policy Tier1Retry
}

client<llm> GoogleAIUltraNeonLeaf {
  provider "openai-generic"
  options {
    base_url "https://generativelanguage.googleapis.com/v1beta/openai"
    api_key env.GEMINI_API_KEY
    model "gemini-4-neon-aistudio"
    temperature 0.1
    top_p 0.95
  }
  retry_policy Tier1Retry
}

client<llm> GoogleAIUltraHydrogenLeaf {
  provider "openai-generic"
  options {
    base_url "https://generativelanguage.googleapis.com/v1beta/openai"
    api_key env.GEMINI_API_KEY
    model "gemini-4-hydrogen-aistudio"
    temperature 0.1
    top_p 0.95
  }
  retry_policy Tier1Retry
}

client<llm> VertexGemini35FlashLeaf {
  provider "vertex-ai"
  options {
    model env.GEMINI_MODEL
    credentials env.GOOGLE_APPLICATION_CREDENTIALS
    project env.GOOGLE_CLOUD_PROJECT
    location env.GOOGLE_CLOUD_LOCATION
    temperature 0.1
    top_p 0.95
  }
  retry_policy Tier2Retry
}

client<llm> UnslothGemma4Heavy {
  provider "openai-generic"
  options {
    base_url env.UNSLOTH_BASE_URL
    api_key env.UNSLOTH_API_KEY
    model "unsloth/gemma-4-26B-A4B-it-GGUF"
    temperature 0.1
  }
  retry_policy Tier3LocalRetry
}

client<llm> UnslothGemma4Laptop {
  provider "openai-generic"
  options {
    base_url env.UNSLOTH_BASE_URL
    api_key env.UNSLOTH_API_KEY
    model "unsloth/gemma-4-E4B-it-GGUF"
    temperature 0.1
  }
  retry_policy Tier3LocalRetry
}

client<llm> OfflineLocalDirect {
  provider "openai-generic"
  options {
    base_url "http://localhost:8888/v1"
    api_key "local-unsloth"
    model "unsloth/gemma-4-E4B-it-GGUF"
    temperature 0.1
  }
  retry_policy Tier3LocalRetry
}

client<llm> AirgapLocal {
  provider fallback
  options {
    strategy [
      UnslothGemma4Heavy
      UnslothGemma4Laptop
      OfflineLocalDirect
    ]
  }
}

client<llm> Primary {
  provider fallback
  options {
    strategy [
      GoogleAIUltraNeonLeaf
      VertexGemini35FlashLeaf
      UnslothGemma4Heavy
      UnslothGemma4Laptop
      OfflineLocalDirect
    ]
  }
}

client<llm> PrimaryStrong {
  provider fallback
  options {
    strategy [
      GoogleAIUltraCarbonLeaf
      GoogleAIUltraNeonLeaf
      VertexGemini35FlashLeaf
      UnslothGemma4Heavy
      OfflineLocalDirect
    ]
  }
}

client<llm> PrimaryFast {
  provider fallback
  options {
    strategy [
      GoogleAIUltraHydrogenLeaf
      GoogleAIUltraNeonLeaf
      UnslothGemma4Laptop
      OfflineLocalDirect
    ]
  }
}
