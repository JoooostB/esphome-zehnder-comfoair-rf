import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import fan
from esphome.const import CONF_CHANNEL, CONF_ID, CONF_UPDATE_INTERVAL

from esphome.components.nrf905 import nRF905Component


DEPENDENCIES = ["nrf905"]

zehnder_ns = cg.esphome_ns.namespace("zehnder")
ZehnderRF = zehnder_ns.class_("ZehnderRF", fan.Fan, cg.Component)

ZehnderModel = zehnder_ns.enum("ZehnderModel")
MODELS = {
    "comfoair": ZehnderModel.MODEL_COMFOAIR,
    "comfofan_s": ZehnderModel.MODEL_COMFOFAN_S,
}

CONF_NRF905 = "nrf905"
CONF_MODEL = "model"

CONFIG_SCHEMA = (
    fan.fan_schema(ZehnderRF)
    .extend(cv.COMPONENT_SCHEMA)
    .extend(
        {
            cv.Required(CONF_NRF905): cv.use_id(nRF905Component),
            cv.Optional(CONF_UPDATE_INTERVAL, default="30s"): cv.update_interval,
            cv.Optional(CONF_CHANNEL, default=118): cv.int_range(min=0, max=511),
            cv.Optional(CONF_MODEL, default="comfoair"): cv.enum(MODELS, lower=True),
        }
    )
)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
    await fan.register_fan(var, config)

    nrf905 = await cg.get_variable(config[CONF_NRF905])
    cg.add(var.set_rf(nrf905))

    cg.add(var.set_update_interval(config[CONF_UPDATE_INTERVAL]))
    cg.add(var.set_channel(config[CONF_CHANNEL]))
    cg.add(var.set_model(config[CONF_MODEL]))
