// Standalone HMGCC Co-Creation Polyglot BAML Codegen Targets (Python Pydantic + TypeScript)

generator target_py {
  output_type "python/pydantic"
  output_dir ".."
  version "0.226.3"
  default_client_mode "async"
}

generator target_ts {
  output_type "typescript"
  output_dir "../web/packages/baml-types"
  version "0.226.3"
  default_client_mode "async"
}
