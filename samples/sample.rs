// Visual QA sample for Rust syntax & semantic highlighting
use std::collections::HashMap;

const MAX_NODES: usize = 1024;

#[derive(Debug, Clone)]
pub struct GridCell {
    pub x: i32,
    pub y: i32,
    pub walkable: bool,
}

impl GridCell {
    pub fn distance_sq(&self, other: &Self) -> i32 {
        let dx = self.x - other.x;
        let dy = self.y - other.y;
        dx * dx + dy * dy
    }
}

pub fn build_index(cells: &[GridCell]) -> HashMap<usize, bool> {
    let mut map = HashMap::with_capacity(cells.len().min(MAX_NODES));
    for (idx, cell) in cells.iter().enumerate() {
        map.insert(idx, cell.walkable);
    }
    map
}
