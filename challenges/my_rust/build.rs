use std::fs;
use std::io::Write;
use std::path::Path;

fn main() {
    let src_path = Path::new("src");
    let mod_file_path = src_path.join("modules/mod.rs");

    let mut mod_file = fs::File::create(&mod_file_path).expect("Failed to create mod.rs");

    // Read all Rust files in src/modules/
    let entries = fs::read_dir(src_path.join("modules")).expect("Failed to read modules directory");

    for entry in entries {
        if let Ok(entry) = entry {
            let path = entry.path();
            if path.extension().and_then(|s| s.to_str()) == Some("rs") && path.file_name().unwrap() != "mod.rs" {
                let module_name = path.file_stem().unwrap().to_str().unwrap();
                writeln!(mod_file, "pub mod {};", module_name).expect("Failed to write to mod.rs");
            }
        }
    }
}

