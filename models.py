from pydantic import BaseModel

class Step2AutoScan(BaseModel):
    detected_object_name: str
    detected_category: str
    detected_condition: str
    estimated_weight_kg: float
    ai_read_labels_or_text: str

class ComponentValue(BaseModel):
    part_name: str
    material: str
    condition_note: str
    estimated_value_inr: int

class CombinedWasteReport(BaseModel):
    object_name: str
    item_description: str
    waste_type: str
    primary_materials: list[str]
    recyclability_percentage: int
    environmental_hazard_level: str
    recommended_action: str
    disposal_category: str
    why_this_action: str
    recovery_steps: list[str]
    scrap_value_inr: int
    repair_resale_value_inr: int
    value_score_out_of_100: int
    reusable_components: list[ComponentValue]
