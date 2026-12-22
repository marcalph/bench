from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Topic(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TOPIC_UNSPECIFIED: _ClassVar[Topic]
    TOPIC_WORLD_SNAPSHOT: _ClassVar[Topic]
    TOPIC_OPERATOR_REQUEST: _ClassVar[Topic]

class EntityKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ENTITY_KIND_UNSPECIFIED: _ClassVar[EntityKind]
    ENTITY_KIND_UNIT: _ClassVar[EntityKind]
    ENTITY_KIND_TRACK: _ClassVar[EntityKind]
TOPIC_UNSPECIFIED: Topic
TOPIC_WORLD_SNAPSHOT: Topic
TOPIC_OPERATOR_REQUEST: Topic
ENTITY_KIND_UNSPECIFIED: EntityKind
ENTITY_KIND_UNIT: EntityKind
ENTITY_KIND_TRACK: EntityKind

class Entity(_message.Message):
    __slots__ = ("entity_id", "kind", "battery_percent")
    ENTITY_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    BATTERY_PERCENT_FIELD_NUMBER: _ClassVar[int]
    entity_id: str
    kind: EntityKind
    battery_percent: float
    def __init__(self, entity_id: _Optional[str] = ..., kind: _Optional[_Union[EntityKind, str]] = ..., battery_percent: _Optional[float] = ...) -> None: ...

class WorldSnapshot(_message.Message):
    __slots__ = ("sequence_number", "entities")
    SEQUENCE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ENTITIES_FIELD_NUMBER: _ClassVar[int]
    sequence_number: int
    entities: _containers.RepeatedCompositeFieldContainer[Entity]
    def __init__(self, sequence_number: _Optional[int] = ..., entities: _Optional[_Iterable[_Union[Entity, _Mapping]]] = ...) -> None: ...

class OperatorRequest(_message.Message):
    __slots__ = ("asset_entity_id", "target_entity_id")
    ASSET_ENTITY_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ENTITY_ID_FIELD_NUMBER: _ClassVar[int]
    asset_entity_id: str
    target_entity_id: str
    def __init__(self, asset_entity_id: _Optional[str] = ..., target_entity_id: _Optional[str] = ...) -> None: ...

class Event(_message.Message):
    __slots__ = ("world_snapshot", "operator_request")
    WORLD_SNAPSHOT_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_REQUEST_FIELD_NUMBER: _ClassVar[int]
    world_snapshot: WorldSnapshot
    operator_request: OperatorRequest
    def __init__(self, world_snapshot: _Optional[_Union[WorldSnapshot, _Mapping]] = ..., operator_request: _Optional[_Union[OperatorRequest, _Mapping]] = ...) -> None: ...

class Ack(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubscribeRequest(_message.Message):
    __slots__ = ("topics", "entity_kinds")
    TOPICS_FIELD_NUMBER: _ClassVar[int]
    ENTITY_KINDS_FIELD_NUMBER: _ClassVar[int]
    topics: _containers.RepeatedScalarFieldContainer[Topic]
    entity_kinds: _containers.RepeatedScalarFieldContainer[EntityKind]
    def __init__(self, topics: _Optional[_Iterable[_Union[Topic, str]]] = ..., entity_kinds: _Optional[_Iterable[_Union[EntityKind, str]]] = ...) -> None: ...
